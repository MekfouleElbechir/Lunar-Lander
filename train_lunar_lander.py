import gymnasium as gym
from stable_baselines3 import PPO
from stable_baselines3.common.evaluation import evaluate_policy
import os

# -----------------------------
# 1️⃣ Create folders
# -----------------------------
os.makedirs("models", exist_ok=True)
os.makedirs("logs", exist_ok=True)

print("=" * 60)
print("🚀 LUNAR LANDER RL PROJECT - TRAINING (STAGED 1M TIMESTEPS)")
print("=" * 60)

# -----------------------------
# 2️⃣ Create environment (no rendering)
# -----------------------------
print("\n[1/4] Creating training environment...")
env = gym.make("LunarLander-v3")
print("✓ Training environment ready")

# -----------------------------
# 3️⃣ Create PPO agent
# -----------------------------
print("\n[2/4] Creating PPO agent...")
model = PPO(
    "MlpPolicy",
    env,
    verbose=1,
    learning_rate=2.5e-4,
    n_steps=1024,
    batch_size=64,
    n_epochs=10,
    gamma=0.99,
    device="cpu",
    tensorboard_log="./logs/"
)
print("✓ PPO agent created")

# -----------------------------
# 4️⃣ Staged training: 1M timesteps in 4 stages
# -----------------------------
total_stages = 4
timesteps_per_stage = 250_000

for stage in range(total_stages):
    print(f"\n[3/4] Training stage {stage + 1}/{total_stages} ({timesteps_per_stage} timesteps)")
    model.learn(total_timesteps=timesteps_per_stage, progress_bar=True)
    model.save(f"models/ppo_stage_{stage + 1}")
    print(f"✓ Stage {stage + 1} saved")

# -----------------------------
# 5️⃣ Evaluate agent
# -----------------------------
print("\n[4/4] Evaluating trained agent over 30 episodes...")
mean_reward, std_reward = evaluate_policy(
    model,
    env,
    n_eval_episodes=30
)

print(f"\n✓ Average reward: {mean_reward:.2f} +/- {std_reward:.2f}")

# -----------------------------
# 6️⃣ Save final model
# -----------------------------
model.save("models/ppo_lunar_lander_final")
print("✓ Final model saved")

env.close()
