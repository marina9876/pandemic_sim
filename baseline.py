import numpy as np
from env import PandemicEnv

env = PandemicEnv()
state = env.reset()

print("Running baseline policy...\n")

for day in range(10):
    infected = state[:3]

    if infected.sum() > 0:
        action = (infected / infected.sum()) * env.sim.vaccines_per_day
    else:
        action = np.array([0, 0, 0])

    state, reward, done, _ = env.step(action.astype(int))

    print(f"Day {day+1}")
    print(" Action:", action.astype(int))
    print(" State :", state)
    print(" Reward:", reward)
    print("-" * 30)
