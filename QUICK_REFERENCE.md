# 🚀 Quick Reference Card - ZOF Solver

## ⚡ Quick Start (30 seconds)

### Run CLI
```bash
cd ZOF_Project
python ZOF_CLI.py
```

### Run Web App
```bash
python app.py
# Open http://localhost:5000
```

---

## 📋 Project Files At A Glance

```
Core Application:
  ✓ ZOF_CLI.py      → Run this for command-line version
  ✓ app.py          → Run this for web version
  ✓ requirements.txt → Install dependencies

Web Files:
  ✓ templates/index.html   → Web page
  ✓ static/style.css       → Styling
  ✓ static/script.js       → Interactive features

Documentation:
  ✓ README.md              → Full documentation
  ✓ DEPLOYMENT_GUIDE.md    → How to deploy
  ✓ CLI_USER_GUIDE.md      → CLI usage
  ✓ FINAL_CHECKLIST.md     → Pre-submission check
  ✓ PROJECT_SUMMARY.md     → This project overview

Deployment:
  ✓ Procfile               → For cloud deployment
  ✓ .gitignore            → Git configuration
  ✓ ZOF_hosted_webGUI_link.txt → Fill this out after deploying

Testing:
  ✓ test_cli.py           → Test CLI (all pass ✓)
  ✓ test_api.py           → Test Web API (all pass ✓)
```

---

## 🎯 The 6 Methods

| # | Method | When to Use | Need |
|---|--------|-----------|------|
| 1 | **Bisection** | Know where sign changes | a, b |
| 2 | **Regula Falsi** | Like Bisection but faster | a, b |
| 3 | **Secant** | No derivative available | x₀, x₁ |
| 4 | **Newton-Raphson** | Have derivative | f'(x), x₀ |
| 5 | **Fixed Point** | Can rearrange to x=g(x) | g(x), x₀ |
| 6 | **Modified Secant** | Single point, no derivative | x₀, δ |

---

## 🧪 Test Commands

**Test CLI (all 6 methods):**
```bash
python test_cli.py
```
Expected: ✓ ALL TESTS PASSED (6/6)

**Test Web API (all 6 methods):**
```bash
python test_api.py
```
Expected: ✓ ALL TESTS PASSED (7/7)

---

## 📝 Example: Find √4 (x² - 4 = 0)

### Via CLI
```
Option: 4 (Newton-Raphson)
Function: x**2 - 4
Derivative: 2*x
Initial guess: 2.5
Result: x ≈ 2.0
```

### Via Web
1. Open http://localhost:5000
2. Select "Newton-Raphson Method"
3. Function: `x**2 - 4`
4. Derivative: `2*x`
5. x₀: `2.5`
6. Click "Solve"
7. Result: x ≈ 2.0

---

## 🌐 Deployment (Pick One)

### Render.com (Easiest)
1. Push to GitHub
2. Create Web Service on Render.com
3. Build: `pip install -r requirements.txt`
4. Start: `gunicorn app:app`
5. Done! Your URL is live

### PythonAnywhere
1. Sign up
2. Upload files
3. Create Flask app
4. Install dependencies
5. Reload
6. Your URL is live

### Streamlit Cloud
1. Need Streamlit version (different code)
2. Alternative platforms recommended

---

## 📚 Function Syntax Examples

```python
# Basic
x**2          # x squared
x**3          # x cubed
x + 2         # x plus 2

# Math functions (use "math.")
math.sin(x)   # sine
math.cos(x)   # cosine
math.exp(x)   # e^x
math.log(x)   # ln(x)
math.sqrt(x)  # square root

# Combinations
x**3 - 2*x - 5
x**2 + math.sin(x)
math.exp(-x) - 2
```

---

## ⚙️ Key Parameters

| Parameter | Default | What It Does |
|-----------|---------|-------------|
| **Tolerance** | 1e-6 | Stop when this accurate |
| **Max Iterations** | 100 | Stop if doesn't converge |
| **Delta** | 1e-6 | For Modified Secant |

---

## 🔧 Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Or install manually
pip install Flask==2.3.3 Werkzeug==2.3.7
```

---

## ✅ Before Submission Checklist

- [ ] Run both `test_cli.py` and `test_api.py` → All pass ✓
- [ ] Test CLI locally → Works ✓
- [ ] Test Web GUI locally → Works ✓
- [ ] Deploy to cloud → Works ✓
- [ ] Update `ZOF_hosted_webGUI_link.txt` → Done
- [ ] Push to GitHub → Done
- [ ] Check FINAL_CHECKLIST.md → All checked

---

## ❌ If Something Breaks

| Problem | Solution |
|---------|----------|
| CLI won't start | Check Python version (3.7+) |
| Web won't load | Check Flask is installed: `pip install Flask` |
| CSS/JS not loading | Check file paths and folder structure |
| API returns error | Check function syntax in input |
| Tests fail | Read error message and check code |
| Deployment fails | See DEPLOYMENT_GUIDE.md troubleshooting |

---

## 📞 Documentation Map

```
README.md
  ↓ Project overview & basic setup

CLI_USER_GUIDE.md
  ↓ How to use the command-line version

DEPLOYMENT_GUIDE.md
  ↓ How to deploy to cloud

FINAL_CHECKLIST.md
  ↓ Pre-submission verification

PROJECT_SUMMARY.md
  ↓ Complete implementation summary

This file (QUICK_REFERENCE.md)
  ↓ Quick lookup reference
```

---

## 🎓 Methods Explained Simply

**1. Bisection:** Cut interval in half, keep searching
**2. Regula Falsi:** Like Bisection but smarter cuts
**3. Secant:** Use 2 points to find next guess
**4. Newton-Raphson:** Use tangent line to find next guess
**5. Fixed Point:** Keep applying x = g(x) until stable
**6. Modified Secant:** Secant with automatic derivative

---

## 💾 Files You'll Create During Deployment

After deploying, you'll also have:
- `.git/` → Git repository (created by GitHub)
- `.venv/` → Virtual environment (ignored by .gitignore)
- `__pycache__/` → Python cache files (ignored)

**These are automatically managed - don't worry about them!**

---

## 🎯 Success Criteria

Your project is successful when:
- ✅ All 6 methods work in CLI
- ✅ All 6 methods work in Web UI
- ✅ All tests pass (13/13)
- ✅ Deployed to live URL
- ✅ Documentation is complete
- ✅ GitHub repository is public
- ✅ ZOF_hosted_webGUI_link.txt is filled

---

## 📱 Test on Different Devices

After deploying:
- [ ] Test on desktop (Chrome, Firefox, Safari)
- [ ] Test on tablet (iPad, Android)
- [ ] Test on phone (iPhone, Android)
- [ ] Test on different screen sizes
- [ ] All methods should work everywhere

---

## 🚀 Deployment Timeline

```
Day 1: Code locally and test
  └─ Run test_cli.py ✓
  └─ Run test_api.py ✓
  └─ Test CLI manually ✓
  └─ Test Web GUI manually ✓

Day 2-3: Deploy to cloud
  └─ Choose platform (Render recommended)
  └─ Follow DEPLOYMENT_GUIDE.md
  └─ Test deployed version ✓
  └─ Update ZOF_hosted_webGUI_link.txt

Day 4: Final submission
  └─ Push to GitHub ✓
  └─ Check FINAL_CHECKLIST.md
  └─ Submit project ✓
```

---

## 📊 Project Statistics

- **Total Code:** ~1,000+ lines of Python
- **Documentation:** ~3,000+ lines
- **Methods:** 6/6 ✓
- **Web Features:** 10+ ✓
- **Tests:** 13/13 passing ✓
- **Platforms:** 3+ supported

---

## 🎉 You're All Set!

Your Zero of Functions Solver is:
- ✅ Fully functional
- ✅ Well documented
- ✅ Ready to deploy
- ✅ Ready to submit

**Next Step:** Follow DEPLOYMENT_GUIDE.md to go live!

---

## 🔐 Remember

- Your deployed URL is your proof of completion
- Fill out `ZOF_hosted_webGUI_link.txt` completely
- Keep your GitHub repository public
- Test everything before submitting

---

## 📄 Quick Links in Order

1. Start here: `README.md`
2. Using CLI: `CLI_USER_GUIDE.md`
3. Deploying: `DEPLOYMENT_GUIDE.md`
4. Final check: `FINAL_CHECKLIST.md`
5. Full info: `PROJECT_SUMMARY.md`
6. This file: `QUICK_REFERENCE.md`

---

**Good luck! You've got this! 🚀**

Last updated: November 19, 2025
