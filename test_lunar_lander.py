"""
Lunar Lander RL Project - Testing Script
=========================================
This script loads the trained agent and lets you watch it land the spacecraft!

Run this AFTER training the agent with train_lunar_lander.py
"""

import gymnasium as gym  # <- Use Gymnasium
from stable_baselines3 import PPO
import time

print("=" * 60)
print("🚀 LUNAR LANDER - WATCH THE TRAINED AGENT!")
print("=" * 60)

# Load the trained model
print("\n[1/3] Loading trained model...")
try:
    model = PPO.load("models/ppo_lunar_lander")
    print("✓ Model loaded successfully!")
except:
    print("❌ Error: Model not found!")
    print("   Please run 'python train_lunar_lander.py' first to train the agent")
    exit()

# Create environment with rendering
print("\n[2/3] Creating environment with visualization...")
env = gym.make("LunarLander-v3", render_mode="human")  # <- Use v3
print("✓ Environment ready!")

# Test the agent for multiple episodes
print("\n[3/3] Running trained agent...")
print("   A window will open showing the lunar lander!")
print("   Close the window to stop.\n")

num_episodes = 5  # Watch 5 landing attempts
total_rewards = []

for episode in range(num_episodes):
    obs, info = env.reset()
    done = False
    episode_reward = 0
    steps = 0
    
    print(f"\n🎮 Episode {episode + 1}/{num_episodes}")
    print("-" * 40)
    
    while not done:
        # Agent decides what action to take
        action, _states = model.predict(obs, deterministic=True)
        
        # Perform the action
        obs, reward, terminated, truncated, info = env.step(action)
        done = terminated or truncated
        
        episode_reward += reward
        steps += 1
        
        # Render the environment (show visualization)
        env.render()
        time.sleep(0.01)  # Slow down a bit so we can see
    
    total_rewards.append(episode_reward)
    
    # Print episode results
    print(f"   Steps taken: {steps}")
    print(f"   Total reward: {episode_reward:.2f}")
    
    if episode_reward >= 200:
        print("   Result: 🎉 PERFECT LANDING!")
    elif episode_reward >= 0:
        print("   Result: ✅ Successful landing")
    else:
        print("   Result: 💥 Crashed")

# Final statistics
print("\n" + "=" * 60)
print("📊 FINAL STATISTICS")
print("=" * 60)
print(f"Episodes completed: {num_episodes}")
print(f"Average reward: {sum(total_rewards)/len(total_rewards):.2f}")
print(f"Best landing: {max(total_rewards):.2f}")
print(f"Worst landing: {min(total_rewards):.2f}")

successful_landings = sum(1 for r in total_rewards if r >= 0)
print(f"\nSuccessful landings: {successful_landings}/{num_episodes}")
print(f"Success rate: {(successful_landings/num_episodes)*100:.1f}%")
print("=" * 60)

env.close()
