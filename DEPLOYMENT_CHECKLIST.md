# 🚀 DEPLOYMENT CHECKLIST - GitHub & Cron Job Setup

**Status**: ✅ All files ready for GitHub upload  
**Cron Schedule**: 3 AM UTC Daily  
**Platform**: GitHub Actions (Cloud-based, no server needed)

---

## 📋 Pre-Deployment Checklist

### API Keys Ready?
- [ ] ✅ SerpAPI Key (from [serpapi.com/dashboard](https://serpapi.com/dashboard))
- [ ] ✅ Telegram Bot Token (from [@BotFather](https://t.me/botfather))
- [ ] ✅ Telegram Chat ID (numeric, from getUpdates)
- [ ] ✅ Sheety Bearer Token (from [sheety.co](https://sheety.co))

### GitHub Account Ready?
- [ ] ✅ GitHub account created at [github.com](https://github.com)
- [ ] ✅ Git installed on your computer

### Project Ready?
- [ ] ✅ All code files present
- [ ] ✅ requirements.txt created ✓
- [ ] ✅ .gitignore created ✓
- [ ] ✅ GitHub Actions workflow created ✓
- [ ] ✅ README.md created ✓
- [ ] ✅ Documentation complete ✓

---

## 🎯 Step-by-Step Deployment

### PHASE 1: GitHub Repository Setup (5 minutes)

**Step 1.1: Create GitHub Repository**
- [ ] Go to https://github.com/new
- [ ] Repository name: `Flight_Deals`
- [ ] Description: "Automated flight deal finder with Telegram alerts"
- [ ] Visibility: Public (for free Actions)
- [ ] DO NOT initialize with README/gitignore (we have ours)
- [ ] Click "Create repository"
- [ ] Copy your repository URL

**Step 1.2: Configure Git Locally**
```powershell
# Run in PowerShell
git config --global user.email "your.email@gmail.com"
git config --global user.name "Your Full Name"

# Verify
git config --global user.email
```

### PHASE 2: Push Code to GitHub (5 minutes)

**Step 2.1: Initialize and Push**
```powershell
cd "c:\Users\Qusai Balaawi\PycharmProjects\Flight_Deals(Day_40)"

git init
git add .
git commit -m "Initial commit: Flight Deals Bot - Production Ready"

# Replace YOUR_USERNAME with your GitHub username
git remote add origin https://github.com/YOUR_USERNAME/Flight_Deals.git

git branch -M main
git push -u origin main
```

**When prompted for authentication:**
- Use GitHub username
- For password, use a Personal Access Token:
  1. Go to https://github.com/settings/tokens
  2. Click "Generate new token (classic)"
  3. Give it repo access
  4. Copy and use as password

**Verification:**
- [ ] Go to your GitHub repo
- [ ] You should see all files listed
- [ ] .env.txt should NOT be there (good, .gitignore worked!)

### PHASE 3: Add API Secrets (5 minutes)

**Step 3.1: Add Secrets to GitHub**
1. Go to your GitHub repository
2. Click **Settings** (top menu)
3. Left sidebar: **Secrets and variables** → **Actions**
4. Click **New repository secret** for each:

**Secret 1:**
- Name: `SERPAPI_API_KEY`
- Value: [your SerpAPI key]
- Add secret ✓

**Secret 2:**
- Name: `TELEGRAM_BOT_TOKEN`
- Value: [your Telegram token]
- Add secret ✓

**Secret 3:**
- Name: `TELEGRAM_BOT_CHAT_ID`
- Value: [your chat ID - numbers only]
- Add secret ✓

**Secret 4:**
- Name: `FD_SHEETY_BEARER`
- Value: [your Sheety token]
- Add secret ✓

**Verification:**
- [ ] All 4 secrets appear in the Secrets list
- [ ] No secrets visible (replaced with dots)

### PHASE 4: Enable & Test Workflow (5 minutes)

**Step 4.1: Verify Workflow**
1. Go to your repo → **Actions** tab
2. You should see "Daily Flight Deals Check" workflow
3. If disabled, click **Enable GitHub Actions**

**Step 4.2: Manual Test Run**
1. Click **Daily Flight Deals Check** workflow
2. Click **Run workflow** (top right, white button)
3. Select branch: **main**
4. Click **Run workflow**
5. Wait for completion (30-60 seconds)

**Expected Results:**
- [ ] ✅ Checkmark = Success!
- [ ] Workflow log shows successful execution
- [ ] "flight_deals.log" appears in Artifacts

**If Failed (❌):**
- [ ] Click the failed run
- [ ] Check error message in logs
- [ ] Common issues:
  - Secrets not set correctly
  - Python environment issue
  - API key invalid

---

## 📅 Cron Job Configuration

### Current Schedule
```
Cron Expression: 0 3 * * *
Meaning:        3:00 AM UTC, Every Day
```

### Convert to Your Timezone

| Timezone | Time | Command |
|----------|------|---------|
| UTC | 3:00 AM | `0 3 * * *` |
| GMT/London | 3:00 AM | `0 3 * * *` |
| CET/Paris | 4:00 AM | `0 3 * * *` |
| Dubai | 7:00 AM | `0 3 * * *` |
| EST (US) | 10:00 PM (prev) | `0 3 * * *` |
| PST (US) | 7:00 PM (prev) | `0 3 * * *` |
| IST (India) | 8:30 AM | `0 3 * * *` |
| JST (Japan) | 12:00 PM | `0 3 * * *` |

**To Change Schedule:**
1. Go to `.github/workflows/daily-flight-check.yml` in your repo
2. Find the line: `- cron: '0 3 * * *'`
3. Change the time expression
4. Common examples:
   - `0 9 * * *` = 9 AM UTC
   - `0 14 * * *` = 2 PM UTC
   - `30 5 * * *` = 5:30 AM UTC
4. Commit and push the change

---

## ✅ Monitoring & Maintenance

### Weekly Check
- [ ] Go to Actions tab
- [ ] Verify workflow ran successfully
- [ ] Check for any alerts

### Monthly Check
- [ ] Review logs for errors
- [ ] Verify users are getting alerts
- [ ] Check SerpAPI quota usage

### As Needed
- [ ] Update bot commands in `bot_listener.py`
- [ ] Modify price ranges in `config.py`
- [ ] Add new features in dedicated branches

---

## 📊 Daily Workflow Timeline

```
3:00 AM UTC
    ↓
GitHub Actions triggered
    ↓
Checkout code from main branch
    ↓
Install Python 3.10
    ↓
Install dependencies from requirements.txt
    ↓
Create .env.txt from GitHub Secrets
    ↓
Execute: python main.py
    ├─ Connect to Sheety
    ├─ Get all registered users
    ├─ Search flights via SerpAPI
    ├─ Process results
    ├─ Send Telegram alerts
    └─ Generate logs
    ↓
Upload logs as artifact (30 days retention)
    ↓
✅ Complete (usually <2 minutes)
    ↓
Next run: Tomorrow 3 AM UTC
```

---

## 🔐 Security Checklist

- [ ] ✅ Never commit .env.txt
- [ ] ✅ Use GitHub Secrets for all sensitive data
- [ ] ✅ Use Personal Access Token (not password)
- [ ] ✅ Don't share repo link if private
- [ ] ✅ Review .gitignore covers all secrets
- [ ] ✅ Rotate tokens periodically

---

## 📂 File Structure Summary

```
Flight_Deals/ (GitHub Repository)
├── 📄 main.py                      ← Daily check (runs via GitHub Actions)
├── 📄 bot_listener.py              ← Telegram bot (run locally if needed)
├── 📄 config.py                    ← Centralized settings
├── 📄 utils.py                     ← Helper functions
├── 📄 flight_search.py             ← SerpAPI integration
├── 📄 flight_data.py               ← Data parsing
├── 📄 data_manager.py              ← Sheety database
├── 📄 notification_manager.py       ← Telegram notifications
│
├── 📄 requirements.txt              ← Python dependencies
├── 📄 .gitignore                   ← Files to exclude from git
├── 📄 README.md                    ← Project documentation
├── 📄 GITHUB_SETUP.md              ← GitHub setup guide
├── 📄 GIT_COMMANDS.md              ← Git command reference
├── 📄 IMPROVEMENTS.md              ← Feature improvements
├── 📄 BUG_REPORT.md                ← Bug fixes
│
├── 📁 .github/
│   └── 📁 workflows/
│       └── 📄 daily-flight-check.yml ← GitHub Actions workflow (CRON)
│
└── 📄 .env.txt (NOT in repo)       ← Local secrets only
```

---

## 🚨 Troubleshooting Quick Links

### Push to GitHub Failed
→ See [GIT_COMMANDS.md](GIT_COMMANDS.md) - "Push Failed" section

### GitHub Actions Not Running
→ See [GITHUB_SETUP.md](GITHUB_SETUP.md) - "Actions Not Running" section

### Bot Not Sending Alerts
→ See [README.md](README.md) - "Troubleshooting" section

### Need to Change Cron Time
→ Edit `.github/workflows/daily-flight-check.yml` and change cron expression

---

## 🎉 Success Indicators

✅ **Deployment Complete When:**
- [ ] Repository visible on GitHub
- [ ] All files present (except .env.txt)
- [ ] 4 Secrets are configured
- [ ] GitHub Actions workflow visible and enabled
- [ ] Manual test run successful ✓
- [ ] Logs available in Artifacts

✅ **Cron Job Working When:**
- [ ] Automated run occurs at 3 AM UTC daily
- [ ] New logs generated each day
- [ ] Telegram alerts received (if users registered)

---

## 📞 Need Help?

1. **First Run**: Execute manual test run to verify everything
2. **Review Logs**: Check GitHub Actions logs for detailed error messages
3. **Check Secrets**: Verify all 4 secrets are set correctly
4. **Test Locally**: Run `python main.py` locally to test
5. **Documentation**: Review README.md and IMPROVEMENTS.md

---

## 🎊 Congratulations!

Your Flight Deals Bot is now:
- ✅ Live on GitHub
- ✅ Running automatically every day at 3 AM UTC
- ✅ Fully monitored and logged
- ✅ Production-ready for exhibition

**Next Steps:**
1. Share repo with others
2. Let users register via Telegram `/start`
3. Monitor daily runs in GitHub Actions
4. Update code as needed via git push

---

**Good luck with your exhibition! 🚀**
