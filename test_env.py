from env import PandemicEnv

env = PandemicEnv()
state = env.reset()

print("Initial state:", state)

for day in range(10):
    action = env.action_space.sample()
    state, reward, done, _ = env.step(action)

    print(f"Day {day+1}")
    print(" Action:", action)
    print(" State :", state)
    print(" Reward:", reward)
    print("-" * 30)
