# Telegram bot + DeepSeek (Deploy on Render)

Files:
- main.py
- requirements.txt
- Procfile

How to run locally (for testing):
1. export TELEGRAM_TOKEN="your_telegram_token"
2. export DEEPSEEK_API_KEY="your_deepseek_api_key"
3. pip install -r requirements.txt
4. gunicorn main:app

Deploy:
- Push repo to GitHub
- Create Web Service on Render (connect repo) and set env vars:
  TELEGRAM_TOKEN
  DEEPSEEK_API_KEY
- Set Telegram webhook to Render URL