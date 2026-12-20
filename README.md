# Peddimsetti Gowri Alekya — Portfolio with Google Gmail SMTP (FastAPI, Port 5000)

<div align="center">

<img width="1600" height="771" alt="profile" src="https://github.com/user-attachments/assets/3f099ac3-20e5-4ad7-adca-2ccfe95ca878" />
</div>

## video

https://github.com/user-attachments/assets/2f263db0-6c5f-4ade-b170-14f53dfa0160

## 1. Create a Google App Password (one-time)
1. Open https://myaccount.google.com/security
2. Ensure **2-Step Verification** is enabled.
3. Search for **App passwords**, create one named `Portfolio`, and copy the 16-character code.

## 2. Configure `.env`
Copy `.env.example` to `.env` and paste your 16-character App Password:
```env
PORT=5000
GMAIL_USER=Enter gmail of user
GMAIL_APP_PASSWORD=abcd efgh ijkl mnop
RECIPIENT_EMAIL=Enter RECIPIENT EMAIL
```
*(Change `PORT` in `.env` anytime to use a different port.)*

## 3. Install & Run
```powershell
pip install -r requirements.txt
python server.py
```
Open `http://127.0.0.1:5000` in your browser.
