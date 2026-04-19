# ✈️ Flight Deals Bot

Automated flight deal finder that monitors prices and sends Telegram alerts when deals match your target price. Runs daily via GitHub Actions at 3 AM UTC.

## 🎯 Features

- **Automated Daily Checks** - Runs every day at 3 AM UTC via GitHub Actions
- **Smart Alert System** - Sends Telegram notifications when flights match your budget
- **API Efficiency** - Deduplicates searches across users to save API credits
- **Memory System** - Remembers alerted deals to avoid duplicate notifications
- **Professional Logging** - Comprehensive logs for debugging and monitoring
- **Type-Safe Code** - Full type hints and error handling
- **Input Validation** - Validates IATA codes and price ranges
- **Telegram Bot** - Interactive bot for user registration

## 📦 Setup Instructions

### 1. **Clone the Repository**
```bash
git clone https://github.com/YOUR_USERNAME/Flight_Deals.git
cd Flight_Deals
```

### 2. **Install Python Dependencies**
```bash
pip install -r requirements.txt
```

### 3. **Set Up Environment Variables**

#### Option A: Local Testing (.env file)
Create a `.env.txt` file in the project root:
```
SERPAPI_API_KEY=your_serpapi_key_here
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
TELEGRAM_BOT_CHAT_ID=your_chat_id_here
FD_SHEETY_BEARER=your_sheety_bearer_token_here
```

**⚠️ NEVER commit .env.txt to GitHub!** (Already in .gitignore)

#### Option B: GitHub Actions (Recommended for Deployment)
1. Go to your GitHub repository
2. Settings → Secrets and variables → Actions
3. Add these secrets:
   - `SERPAPI_API_KEY`
   - `TELEGRAM_BOT_TOKEN`
   - `TELEGRAM_BOT_CHAT_ID`
   - `FD_SHEETY_BEARER`

### 4. **Get Your API Keys**

#### SerpAPI
- Sign up at [serpapi.com](https://serpapi.com)
- Get your free API key from dashboard
- Free tier includes 100 searches/month

#### Telegram Bot
- Message [@BotFather](https://t.me/botfather) on Telegram
- Create a new bot with `/newbot`
- Copy the API token
- Get your chat ID by:
  1. Starting your bot
  2. Sending any message
  3. Going to `https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates`
  4. Find your `chat.id` in the response

#### Sheety
- Sign up at [sheety.co](https://sheety.co)
- Connect your Google Sheet with flight data
- Get Bearer token from Settings
- Get your spreadsheet endpoint

### 5. **Initialize Your Database (Google Sheets)**

Your Sheety spreadsheet should have these columns:
- `id` - Auto-increment (Sheety handles this)
- `name` - User's name
- `chatId` - Telegram chat ID
- `city1` - First destination IATA code
- `city2` - Second destination IATA code
- `city3` - Third destination IATA code
- `targetPrice` - Maximum price in JOD
- `lastAlert` - Memory of alerted deals (auto-updated)

### 6. **Push to GitHub**

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Flight Deals Bot"

# Add remote (replace with your repo URL)
git remote add origin https://github.com/YOUR_USERNAME/Flight_Deals.git

# Push to main branch
git branch -M main
git push -u origin main
```

## 🚀 Running the Bot

### Local Testing
```bash
# Run daily flight check
python main.py

# Start Telegram bot listener
python bot_listener.py
```

### Automated (GitHub Actions)
The bot automatically runs daily at **3 AM UTC**. 

To trigger manually:
1. Go to your GitHub repository
2. Actions → Daily Flight Deals Check
3. Click "Run workflow"

## 📁 Project Structure

```
Flight_Deals/
├── main.py                      # Daily flight check (runs via cron)
├── bot_listener.py              # Telegram bot (runs locally)
├── flight_search.py             # SerpAPI integration
├── flight_data.py               # Flight data parsing
├── data_manager.py              # Sheety database management
├── notification_manager.py       # Telegram notifications
├── config.py                    # Centralized configuration
├── utils.py                     # Utility functions & logging
├── requirements.txt             # Python dependencies
├── .gitignore                   # Git ignore rules
├── .github/workflows/
│   └── daily-flight-check.yml   # GitHub Actions cron job
├── IMPROVEMENTS.md              # Complete improvement list
├── BUG_REPORT.md               # Bug fixes documentation
└── README.md                   # This file
```

## 📊 Usage

### Via Telegram Bot (Local)
```bash
python bot_listener.py
```
Then in Telegram:
- `/start` - Register for alerts
- `/help` - Show help message
- `/status` - View your subscriptions
- `/unsubscribe` - Stop alerts

### Via Daily Check (GitHub Actions)
Automatically runs at 3 AM UTC. Monitor logs in:
- GitHub Actions → Run Details
- Artifacts section (flight_deals.log)

## 📝 Configuration

Edit `config.py` to customize:
```python
ORIGIN_CITY_CODE = "AMM"              # Default: Amman
SEARCH_RANGE_DAYS = 14                # Default: 14 days ahead
MIN_TARGET_PRICE = 50                 # Default: 50 JOD
MAX_TARGET_PRICE = 1000               # Default: 1000 JOD
MAX_CITIES_PER_USER = 3               # Default: 3 cities per user
CACHE_EXPIRE_HOURS = 12               # Default: 12 hours cache
```

## 🔍 Monitoring

### View Logs
```bash
# Tail the log file
tail -f flight_deals.log

# Or view full logs
cat flight_deals.log
```

### Check GitHub Actions Status
1. Go to your repo → Actions tab
2. View "Daily Flight Deals Check" workflow
3. Click on any run to see detailed logs
4. Download logs from Artifacts

## 🐛 Troubleshooting

### Bot not sending messages
- Check TELEGRAM_BOT_TOKEN is correct
- Verify TELEGRAM_BOT_CHAT_ID is a number
- Test bot with `/start` command

### No flights found
- Verify IATA codes are correct (3 letters, uppercase)
- Check SerpAPI quota hasn't been exceeded
- Verify database has users registered

### GitHub Actions failing
1. Check Actions tab for error logs
2. Verify all secrets are set correctly
3. Test locally first: `python main.py`

### API rate limits
- SerpAPI: 100 searches/month free tier
- Telegram: 30 messages/second limit
- Sheety: Depends on your plan

## 📈 Future Enhancements

- [ ] Price history tracking
- [ ] Price trend analysis
- [ ] Comparison with previous searches
- [ ] Multiple origin cities
- [ ] Email notifications
- [ ] Web dashboard
- [ ] User management portal

## 📜 License

MIT License - Feel free to use, modify, and distribute.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📞 Support

For issues, bugs, or feature requests:
1. Check [BUG_REPORT.md](BUG_REPORT.md) for known issues
2. Check [IMPROVEMENTS.md](IMPROVEMENTS.md) for completed enhancements
3. Create a GitHub Issue with details

## 🎉 Exhibition Ready!

This bot is production-ready with:
- ✅ Comprehensive error handling
- ✅ Full type hints
- ✅ Professional logging
- ✅ Input validation
- ✅ Automated testing via GitHub Actions
- ✅ Clean code architecture
- ✅ Detailed documentation

---

**Made with ❤️ for flight deal hunters everywhere**
