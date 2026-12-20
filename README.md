# Peddimsetti Gowri Alekya — Portfolio with Google Gmail SMTP (FastAPI, Port 5000)

## 1. Create a Google App Password (one-time)
1. Open https://myaccount.google.com/security
2. Ensure **2-Step Verification** is enabled.
3. Search for **App passwords**, create one named `Portfolio`, and copy the 16-character code.

## 2. Configure `.env`
Copy `.env.example` to `.env` and paste your 16-character App Password:
```env
PORT=5000
GMAIL_USER=gowrialekyapeddimsetti@gmail.com
GMAIL_APP_PASSWORD=abcd efgh ijkl mnop
RECIPIENT_EMAIL=gowrialekyapeddimsetti@gmail.com
```
*(Change `PORT` in `.env` anytime to use a different port.)*

## 3. Install & Run
```powershell
pip install -r requirements.txt
python server.py
```
Open `http://127.0.0.1:5000` in your browser.
