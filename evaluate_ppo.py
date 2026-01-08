import numpy as np
from stable_baselines3 import PPO
from env import PandemicEnv

env = PandemicEnv()
model = PPO.load("ppo_pandemic_model")

state, _ = env.reset()

print("Evaluating PPO policy...\n")

for day in range(10):
    action, _ = model.predict(state, deterministic=True)
    state, reward, terminated, truncated, _ = env.step(action)

    print(f"Day {day+1}")
    print(" Action:", action.astype(int))
    print(" State :", state)
    print(" Reward:", reward)
    print("-" * 30)

    if terminated or truncated:
        break
