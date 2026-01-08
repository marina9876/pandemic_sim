import gymnasium as gym
import numpy as np
from simulator import PandemicSimulator


class PandemicEnv(gym.Env):
    def __init__(self):
        super(PandemicEnv, self).__init__()

        self.sim = PandemicSimulator()
        self.max_days = 120
        self.current_day = 0

        # ---------
        # Action space
        # ---------
        # Vaccines allocated to 3 regions (0–40 each)
        self.action_space = gym.spaces.Box(
            low=0,
            high=40,
            shape=(3,),
            dtype=np.int32
        )

        # ---------
        # Observation space
        # ---------
        # [I1, I2, I3, ICU_used, remaining_vaccines]
        self.observation_space = gym.spaces.Box(
            low=0,
            high=1000,
            shape=(5,),
            dtype=np.float32
        )

    # def reset(self):
    #     self.sim = PandemicSimulator()
    #     self.current_day = 0
    #     # return self._get_state()
    #     return self._get_state(), {}

    def reset(self, *, seed=None, options=None):
        super().reset(seed=seed)
        self.sim = PandemicSimulator()
        self.current_day = 0
        return self._get_state(), {}

    def step(self, action):
        self.current_day += 1

        # Normalize action to respect vaccine limit
        action = np.clip(action, 0, 40).astype(int)
        if action.sum() > self.sim.vaccines_per_day:
            action = (action / action.sum() * self.sim.vaccines_per_day).astype(int)

        # Apply vaccines chosen by agent
        self.sim.apply_vaccines(action)

        # Run one day of simulation
        self.sim.spread_infection()
        self.sim.update_health_states()

        # Get new state
        state = self._get_state()

        # ---------
        # Reward
        # ---------
        new_infections = sum(
            1 for p in self.sim.people if p.state.name in ["E", "A", "I"]
        )
        deaths = self.sim.history["D"][-1] if self.sim.history["D"] else 0

        reward = - (new_infections + 5 * deaths)

        done = self.current_day >= self.max_days

        # return state, reward, done, {}
        terminated = False
        truncated = self.current_day >= self.max_days
        return state, reward, terminated, truncated, {}

    def _get_state(self):
        infected_per_region = [0, 0, 0]

        for p in self.sim.people:
            if p.state.name in ["E", "A", "I"]:
                infected_per_region[p.region] += 1

        icu_used = sum(
            1 for p in self.sim.people if p.state.name == "I"
        )

        return np.array(
            infected_per_region +
            [icu_used, self.sim.vaccines_per_day],
            dtype=np.float32
        )
