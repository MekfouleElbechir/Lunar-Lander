"""
Installation Test Script
========================
Run this to check if all libraries are installed correctly.
"""

print("=" * 60)
print("🔍 CHECKING INSTALLATIONS")
print("=" * 60)

import sys
print(f"\n✓ Python Version: {sys.version}")
print(f"  Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")

# Test imports
tests = []

# Test 1: stable-baselines3
try:
    import stable_baselines3
    from stable_baselines3 import PPO
    print("\n✅ stable-baselines3: INSTALLED")
    print(f"   Version: {stable_baselines3.__version__}")
    tests.append(True)
except ImportError as e:
    print("\n❌ stable-baselines3: NOT INSTALLED")
    print(f"   Error: {e}")
    print("   Fix: pip install stable-baselines3")
    tests.append(False)

# Test 2: gymnasium
try:
    import gymnasium
    print("\n✅ gymnasium: INSTALLED")
    print(f"   Version: {gymnasium.__version__}")
    tests.append(True)
except ImportError as e:
    print("\n❌ gymnasium: NOT INSTALLED")
    print(f"   Error: {e}")
    print("   Fix: pip install gymnasium")
    tests.append(False)

# Test 3: gym (older version, still needed)
try:
    import gym
    print("\n✅ gym: INSTALLED")
    print(f"   Version: {gym.__version__}")
    tests.append(True)
except ImportError as e:
    print("\n❌ gym: NOT INSTALLED")
    print(f"   Error: {e}")
    print("   Fix: pip install gym")
    tests.append(False)

# Test 4: matplotlib
try:
    import matplotlib
    import matplotlib.pyplot as plt
    print("\n✅ matplotlib: INSTALLED")
    print(f"   Version: {matplotlib.__version__}")
    tests.append(True)
except ImportError as e:
    print("\n❌ matplotlib: NOT INSTALLED")
    print(f"   Error: {e}")
    print("   Fix: pip install matplotlib")
    tests.append(False)

# Test 5: numpy
try:
    import numpy as np
    print("\n✅ numpy: INSTALLED")
    print(f"   Version: {np.__version__}")
    tests.append(True)
except ImportError as e:
    print("\n❌ numpy: NOT INSTALLED")
    print(f"   Error: {e}")
    print("   Fix: pip install numpy")
    tests.append(False)

# Test 6: pygame
try:
    import pygame
    print("\n✅ pygame: INSTALLED")
    print(f"   Version: {pygame.__version__}")
    tests.append(True)
except ImportError as e:
    print("\n❌ pygame: NOT INSTALLED")
    print(f"   Error: {e}")
    print("   Fix: pip install pygame")
    tests.append(False)

# Test 7: Can we create the environment?
print("\n" + "-" * 60)
print("🎮 TESTING LUNAR LANDER ENVIRONMENT")
print("-" * 60)
try:
    import gym
    env = gym.make('LunarLander-v2')
    print("\n✅ LunarLander-v2 environment: WORKING")
    print(f"   State space: {env.observation_space.shape[0]} dimensions")
    print(f"   Action space: {env.action_space.n} actions")
    env.close()
    tests.append(True)
except Exception as e:
    print("\n❌ LunarLander-v2 environment: FAILED")
    print(f"   Error: {e}")
    print("   This might work anyway - try running the main script")
    tests.append(False)

# Final summary
print("\n" + "=" * 60)
print("📊 SUMMARY")
print("=" * 60)
passed = sum(tests)
total = len(tests)
print(f"\nTests Passed: {passed}/{total}")

if passed == total:
    print("\n🎉 SUCCESS! Everything is installed correctly!")
    print("✅ You're ready to run the project!")
    print("\nNext steps:")
    print("  1. Run: python train_lunar_lander.py")
    print("  2. Run: python test_lunar_lander.py")
    print("  3. Run: python visualize_results.py")
elif passed >= total - 2:
    print("\n⚠️  Almost there! Fix the missing libraries above.")
    print("   The project might still work if only pygame is missing.")
else:
    print("\n❌ Please install the missing libraries.")
    print("\n💡 Quick fix - run this command:")
    print("   pip install stable-baselines3 gymnasium gym matplotlib numpy pygame")

print("=" * 60)
