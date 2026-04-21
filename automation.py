# automation.py (additional functions)
import os
import subprocess
import platform
import smtplib
from email.message import EmailMessage
from logger import log_action
from typing import List
from pathlib import Path
import shlex

# --- Desktop TTS (pyttsx3) ---
def speak(text: str):
    try:
        import pyttsx3
    except ImportError:
        return {"success": False, "error": "pyttsx3 not installed. pip install pyttsx3"}
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
        log_action({"source":"automation", "action":"speak", "text": text[:200]})
        return {"success": True}
    except Exception as e:
        return {"success": False, "error": str(e)}

# --- Open a URL in default browser ---
def open_url(url: str):
    try:
        import webbrowser
        webbrowser.open(url)
        log_action({"source":"automation", "action":"open_url", "url": url})
        return {"success": True, "url": url}
    except Exception as e:
        return {"success": False, "error": str(e)}

# --- Send email via SMTP (requires env vars) ---
def send_email(to: str, subject: str, body: str):
    """
    Expects these environment variables to be set:
      SMTP_SERVER, SMTP_PORT, SMTP_USER, SMTP_PASS
    """
    try:
        smtp_server = os.getenv("SMTP_SERVER")
        smtp_port = int(os.getenv("SMTP_PORT", "587"))
        smtp_user = os.getenv("SMTP_USER")
        smtp_pass = os.getenv("SMTP_PASS")
        if not smtp_server or not smtp_user or not smtp_pass:
            return {"success": False, "error": "SMTP not configured. Set SMTP_SERVER, SMTP_USER, SMTP_PASS environment vars."}

        msg = EmailMessage()
        msg["From"] = smtp_user
        msg["To"] = to
        msg["Subject"] = subject
        msg.set_content(body)

        with smtplib.SMTP(smtp_server, smtp_port) as s:
            s.starttls()
            s.login(smtp_user, smtp_pass)
            s.send_message(msg)
        log_action({"source":"automation", "action":"send_email", "to": to, "subject": subject})
        return {"success": True}
    except Exception as e:
        return {"success": False, "error": str(e)}

# --- Open mobile (Android) app using ADB ---
def open_mobile_app(package: str, activity: str = None):
    """
    Uses adb (Android Debug Bridge). Requires 'adb' in PATH and device connected via USB or TCP.
    For Instagram: package = 'com.instagram.android'
    """
    try:
        # Basic check if adb exists
        adb = "adb"
        # Build command
        if activity:
            cmd = f"{adb} shell am start -n {shlex.quote(package)}/{shlex.quote(activity)}"
        else:
            # Use monkey to launch main activity
            cmd = f"{adb} shell monkey -p {shlex.quote(package)} -c android.intent.category.LAUNCHER 1"
        subprocess.Popen(shlex.split(cmd))
        log_action({"source":"automation", "action":"open_mobile_app", "package": package, "activity": activity})
        return {"success": True, "package": package, "activity": activity}
    except Exception as e:
        return {"success": False, "error": str(e)}
