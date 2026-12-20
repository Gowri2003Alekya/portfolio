import os
import smtplib
from email.message import EmailMessage
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, EmailStr, Field

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

GMAIL_USER = os.getenv("GMAIL_USER", "gowrialekyapeddimsetti@gmail.com").strip()
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD", "").replace(" ", "").strip()
RECIPIENT_EMAIL = os.getenv("RECIPIENT_EMAIL", GMAIL_USER).strip()

app = FastAPI(title="Gowri Alekya Portfolio + Gmail SMTP")


class ContactPayload(BaseModel):
    name: str = Field(..., min_length=1, max_length=120)
    email: EmailStr
    message: str = Field(..., min_length=1, max_length=5000)


@app.get("/")
def serve_home():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/Gowri_Alekya_Resume.pdf")
def serve_resume():
    pdf_path = STATIC_DIR / "Gowri_Alekya_Resume.pdf"
    if not pdf_path.exists():
        raise HTTPException(status_code=404, detail="Resume PDF not found.")
    return FileResponse(pdf_path, media_type="application/pdf", filename="Gowri_Alekya_Resume.pdf")


@app.post("/api/contact")
def send_contact_email(payload: ContactPayload):
    if not GMAIL_APP_PASSWORD:
        raise HTTPException(
            status_code=500,
            detail="GMAIL_APP_PASSWORD is missing in .env. Add your 16-character Google App Password and restart the server.",
        )

    msg = EmailMessage()
    msg["Subject"] = f"Portfolio Contact from {payload.name}"
    msg["From"] = GMAIL_USER
    msg["To"] = RECIPIENT_EMAIL
    msg["Reply-To"] = payload.email
    msg.set_content(
        f"New message from your portfolio website:\n\n"
        f"Name: {payload.name}\n"
        f"Email: {payload.email}\n\n"
        f"Message:\n{payload.message}\n"
    )

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=15) as smtp:
            smtp.login(GMAIL_USER, GMAIL_APP_PASSWORD)
            smtp.send_message(msg)
        return {"ok": True, "message": "Email sent successfully"}
    except smtplib.SMTPAuthenticationError as exc:
        raise HTTPException(
            status_code=500,
            detail="Gmail SMTP authentication failed. Check GMAIL_USER and your 16-character Google App Password in .env.",
        ) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"SMTP error: {exc}") from exc


if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", "5000"))
    uvicorn.run("server:app", host="127.0.0.1", port=port, reload=True)
