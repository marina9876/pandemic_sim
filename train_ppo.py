from stable_baselines3 import PPO
from stable_baselines3.common.env_checker import check_env
from env import PandemicEnv

# Create environment
env = PandemicEnv()

# Optional but VERY good practice
check_env(env)

# Create PPO model
model = PPO(
    policy="MlpPolicy",
    env=env,
    verbose=1,
    learning_rate=3e-4,
    n_steps=2048,
    batch_size=64,
    gamma=0.99
)

# Train the agent
print("Training PPO agent...")
model.learn(total_timesteps=50000)

# Save trained model
model.save("ppo_pandemic_model")

print("Training complete. Model saved.")
