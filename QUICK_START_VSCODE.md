# 🚀 QUICK START - VS Code with Python 3.12

## ⚡ Super Fast Setup (3 Steps)

---

### Step 1: Install Libraries (2 minutes)

Open **Terminal** in VS Code and run:

```bash
pip install stable-baselines3 gymnasium gym matplotlib numpy pygame
```

**That's it!** All libraries in one command.

---

### Step 2: Test Installation (30 seconds)

Run the test script:

```bash
python test_installation.py
```

You should see:
```
✅ stable-baselines3: INSTALLED
✅ gymnasium: INSTALLED
✅ gym: INSTALLED
✅ matplotlib: INSTALLED
✅ numpy: INSTALLED
✅ pygame: INSTALLED
🎉 SUCCESS! Everything is installed correctly!
```

If you see ❌ errors, read the fix commands shown.

---

### Step 3: Run the Project! (10 minutes)

```bash
# Train the agent (5-10 minutes)
python train_lunar_lander.py

# Watch it land! (opens a window)
python test_lunar_lander.py

# Create graphs
python visualize_results.py
```

**Done!** 🎉

---

## 🎯 Expected Output

### After Training:
```
Before Training:  -180.45 ± 65.23
After Training:   210.67 ± 45.12
Improvement:      +391.12 🚀
```

### When Testing:
- A window opens
- You see the spacecraft
- It lands successfully!
- Statistics printed in terminal

### After Visualization:
- Folder `plots/` created
- 3 PNG files inside
- Use these for your report!

---

## 🖥️ VS Code Tips

### Opening Terminal:
- Menu: **View → Terminal**
- Or press: **Ctrl + `** (backtick)

### Running Python Files:
**Method 1**: Click ▶️ button (top right)
**Method 2**: Right-click file → "Run Python File in Terminal"
**Method 3**: Type in terminal: `python filename.py`

### Selecting Python Version:
1. Press **Ctrl + Shift + P**
2. Type "Python: Select Interpreter"
3. Choose **Python 3.12**

---

## 📁 Your Project Folder Should Look Like:

```
lunar_lander_project/
│
├── train_lunar_lander.py       ← Run this FIRST
├── test_lunar_lander.py        ← Run this SECOND
├── visualize_results.py        ← Run this THIRD
├── test_installation.py        ← Run this to CHECK setup
│
├── models/                     ← Created after training
│   └── ppo_lunar_lander.zip
│
├── plots/                      ← Created after visualization
│   ├── learning_curve.png
│   ├── before_after_comparison.png
│   └── reward_distribution.png
│
└── logs/                       ← Created during training
```

---

## ⚠️ Common Issues (Python 3.12)

### Issue: "python is not recognized"
Try these in order:
```bash
py train_lunar_lander.py
python3 train_lunar_lander.py
py -3.12 train_lunar_lander.py
```

### Issue: "No module named 'stable_baselines3'"
```bash
python -m pip install stable-baselines3
```

### Issue: "Microsoft Visual C++ 14.0 is required" (Windows)
```bash
pip install --upgrade pip setuptools wheel
pip install stable-baselines3
```

If still doesn't work:
1. Download: https://visualstudio.microsoft.com/visual-cpp-build-tools/
2. Install "Desktop development with C++"
3. Restart computer
4. Try again

### Issue: Permission denied (Mac/Linux)
```bash
pip install --user stable-baselines3 gymnasium gym matplotlib numpy pygame
```

### Issue: Window doesn't open
Make sure pygame is installed:
```bash
pip install pygame
```

---

## 🎮 Alternative: If You Can't Install

If installation fails, you can still use Google Colab:
1. Download: `Lunar_Lander_RL_Project.ipynb`
2. Upload to: https://colab.research.google.com/
3. Run all cells
4. Done!

---

## ✅ Checklist Before Running

- [ ] Python 3.12 installed
- [ ] VS Code installed
- [ ] All libraries installed (run `test_installation.py`)
- [ ] All 4 Python files in one folder
- [ ] Terminal open in VS Code

**Ready?** Run `python train_lunar_lander.py`! 🚀

---

## 📞 Still Having Issues?

### Check Python Version:
```bash
python --version
```
Should show: `Python 3.12.x`

### Check pip:
```bash
pip --version
```
Should work without errors

### Reinstall Everything:
```bash
pip uninstall stable-baselines3 gymnasium gym -y
pip install stable-baselines3 gymnasium gym matplotlib numpy pygame
```

---

## 🎯 Success Signs

✅ `test_installation.py` shows all green checkmarks
✅ `train_lunar_lander.py` runs without errors
✅ You see "Training complete!"
✅ `test_lunar_lander.py` opens a window
✅ You see the spacecraft landing
✅ `plots/` folder contains 3 PNG files

**If you see all these → Perfect! You're done!** 🎉

---

## 💡 Pro Tips

1. **First time?** Run `test_installation.py` before anything else
2. **Close other programs** while training (frees up RAM)
3. **Don't close VS Code** during training
4. **Save the plots** for your report
5. **The GIF** (if created) is great for presentations!

---

**Good luck with your project! 🚀**

Your setup: **VS Code + Python 3.12 = Perfect!** ✅
