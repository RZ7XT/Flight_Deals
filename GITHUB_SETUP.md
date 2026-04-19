# 🚀 GitHub Setup Guide - Step by Step

Follow these steps to upload your Flight Deals Bot to GitHub and set up automated daily execution.

## ✅ Pre-requisites

- GitHub account (free at [github.com](https://github.com))
- Git installed on your computer
- All API keys ready (SerpAPI, Telegram, Sheety)

---

## Step 1: Create a GitHub Repository

1. Go to [github.com/new](https://github.com/new)
2. Fill in details:
   - **Repository name**: `Flight_Deals` (or your preferred name)
   - **Description**: "Automated flight deal finder with Telegram alerts"
   - **Visibility**: Public (for free GitHub Actions) or Private
   - **Initialize with**: Leave unchecked (we'll push existing code)
3. Click **Create repository**

---

## Step 2: Configure Git Locally

Open PowerShell in your project directory and run:

```powershell
# Configure git user (use your GitHub email & name)
git config --global user.email "your.email@gmail.com"
git config --global user.name "Your Name"

# Verify configuration
git config --global user.email
git config --global user.name
```

---

## Step 3: Initialize Local Repository

```powershell
cd "c:\Users\Qusai Balaawi\PycharmProjects\Flight_Deals(Day_40)"

# Initialize git
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Flight Deals Bot - Production Ready"
```

---

## Step 4: Connect to GitHub & Push Code

```powershell
# Replace YOUR_USERNAME and REPO_NAME with your values
git remote add origin https://github.com/YOUR_USERNAME/Flight_Deals.git

# Set main as default branch
git branch -M main

# Push to GitHub
git push -u origin main
```

**You'll be prompted for authentication:**
- Use GitHub username and password, OR
- Use a Personal Access Token (recommended)

### Generate Personal Access Token (Recommended)

1. Go to [github.com/settings/tokens](https://github.com/settings/tokens)
2. Click "Generate new token" → "Generate new token (classic)"
3. Set:
   - **Name**: `Flight Deals Bot`
   - **Expiration**: 90 days (or longer)
   - **Scopes**: ✓ repo (full control of repositories)
4. Click "Generate token"
5. **Copy the token** (you won't see it again!)
6. Use this token as password when pushing to GitHub

---

## Step 5: Add API Keys to GitHub Secrets

1. Go to your GitHub repository
2. Click **Settings** (top menu)
3. On the left sidebar, click **Secrets and variables** → **Actions**
4. Click **New repository secret** and add each:

### Secret #1: SERPAPI_API_KEY
- **Name**: `SERPAPI_API_KEY`
- **Value**: Your SerpAPI key from [serpapi.com/dashboard](https://serpapi.com/dashboard)
- Click **Add secret**

### Secret #2: TELEGRAM_BOT_TOKEN
- **Name**: `TELEGRAM_BOT_TOKEN`
- **Value**: Token from [@BotFather](https://t.me/botfather)
- Click **Add secret**

### Secret #3: TELEGRAM_BOT_CHAT_ID
- **Name**: `TELEGRAM_BOT_CHAT_ID`
- **Value**: Your Telegram chat ID (number only)
- Click **Add secret**

### Secret #4: FD_SHEETY_BEARER
- **Name**: `FD_SHEETY_BEARER`
- **Value**: Your Sheety API Bearer token
- Click **Add secret**

**Result**: You should have 4 secrets listed.

---

## Step 6: Enable GitHub Actions

1. Go to your repository
2. Click **Actions** tab
3. You should see "Daily Flight Deals Check" workflow
4. If greyed out, click **Enable GitHub Actions**

---

## Step 7: Verify Workflow Setup

1. Click **Actions** tab
2. Click **Daily Flight Deals Check** workflow
3. You should see:
   - ✅ Schedule: 0 3 * * * (3 AM UTC every day)
   - ✅ Manual trigger enabled (workflow_dispatch)

### Test the Workflow Manually

1. Go to **Actions** → **Daily Flight Deals Check**
2. Click **Run workflow** (top right)
3. Select **Branch: main**
4. Click **Run workflow** button
5. Wait for it to complete (usually 30-60 seconds)

**Expected Result**: 
- ✅ Green checkmark = Success
- If red ❌, check the run details for error messages

---

## Step 8: Monitor Scheduled Runs

The bot will now run automatically:
- **Time**: 3 AM UTC every day
- **UTC to Your Time**:
  - UTC 3 AM = 6 AM CET = 5 AM GMT
  - Adjust based on your timezone

### Check Run History

1. Go to **Actions** → **Daily Flight Deals Check**
2. You'll see all runs listed with dates/times
3. Click any run to see detailed logs
4. Download logs from **Artifacts** section

---

## Step 9: Local Testing (Optional)

To test locally before relying on GitHub Actions:

```powershell
# Install dependencies
pip install -r requirements.txt

# Create .env.txt with your keys
# (See README.md for format)

# Run the daily check
python main.py

# Should see output like:
# ---- Searching 3 cities for flights ----
# ✅ Daily check completed!
```

---

## 🎯 You're Done!

Your bot is now:
- ✅ Hosted on GitHub
- ✅ Running automatically at 3 AM UTC daily
- ✅ Sending Telegram alerts
- ✅ Fully monitored with GitHub Actions

---

## 📊 Daily Workflow

```
3:00 AM UTC Every Day
    ↓
GitHub Actions starts
    ↓
Checks out latest code
    ↓
Installs dependencies
    ↓
Creates .env from secrets
    ↓
Runs main.py
    ↓
Searches all user cities
    ↓
Sends Telegram alerts for deals
    ↓
Uploads logs to artifacts
    ↓
✅ Complete!
```

---

## ⚠️ Important Notes

### Security
- ✅ Never commit .env.txt (it's in .gitignore)
- ✅ Use GitHub Secrets for sensitive data
- ✅ Use Personal Access Token for Git authentication
- ✅ Don't share repository link if private

### Costs
- ✅ GitHub Actions: Free for public repos (2,000 minutes/month)
- ✅ This bot uses <5 minutes per day (400 minutes/month)
- ✅ Well within free tier!

### Timezone
- Workflow runs at 3 AM **UTC**
- Convert to your timezone:
  - London: 3 AM UTC
  - Europe/Paris: 4 AM UTC
  - US/Eastern: 10 PM UTC (previous day)
  - Asia/Dubai: 7 AM UTC

---

## 🔧 Troubleshooting

### Push Failed: "fatal: not a git repository"
```powershell
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/Flight_Deals.git
git branch -M main
git push -u origin main
```

### Push Failed: Authentication Error
- Check Personal Access Token is correct
- Token might be expired (max 90 days)
- Generate new token at [github.com/settings/tokens](https://github.com/settings/tokens)

### Actions Not Running
- Check workflow file: `.github/workflows/daily-flight-check.yml`
- Verify all 4 secrets are set
- Enable Actions in repository settings

### Bot Not Sending Alerts
- Check Telegram secrets are correct
- Verify users are registered in Sheety
- Check GitHub Actions logs for errors

---

## 📞 Support

- Check [README.md](README.md) for general info
- Check [BUG_REPORT.md](BUG_REPORT.md) for known issues
- Check [IMPROVEMENTS.md](IMPROVEMENTS.md) for features
- View GitHub Actions logs for real-time debugging

---

**Congratulations! Your Flight Deals Bot is live!** 🎉

Now users can register via Telegram `/start`, and the bot will automatically check flights and send alerts every day at 3 AM UTC!
