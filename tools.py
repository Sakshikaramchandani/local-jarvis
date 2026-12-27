import os
import shutil
from datetime import datetime
from difflib import get_close_matches

# Only these apps can be opened
APPS = {"notepad": "notepad.exe", "calculator": "calc.exe", "chrome": "chrome.exe"}


def get_time() -> str:
    """Get the current date and time."""
    return datetime.now().strftime("%d %B %Y, %I:%M %p")


def get_disk_space() -> str:
    """Get the free space on the D: drive."""
    total, used, free = shutil.disk_usage("D:\\")
    return f"{free / 1024**3:.1f} GB free out of {total / 1024**3:.1f} GB"


def open_app(name: str) -> str:
    """Open an app on the laptop.

    Args:
        name: one of notepad, calculator, chrome
    """
    app = APPS.get(name.lower())
    if not app:
        return f"Not allowed. I can only open: {', '.join(APPS)}"
    os.startfile(app)
    return f"Opened {name}"


TOOLS = {"get_time": get_time, "get_disk_space": get_disk_space, "open_app": open_app}

import json
import time
import webbrowser
from urllib.parse import quote

import pyautogui


def open_youtube(search: str = "") -> str:
    """Open YouTube, optionally searching for something.

    Args:
        search: what to search for, or empty for the home page
    """
    url = "https://www.youtube.com"
    if search:
        url += "/results?search_query=" + quote(search)
    webbrowser.open(url)
    return "Opened YouTube"


def send_whatsapp(contact: str, message: str) -> str:
    """Send a WhatsApp message to a saved contact.

    Args:
        contact: the contact's saved name
        message: the text to send
    """
    with open("data/contacts.json", encoding="utf-8") as f:
        contacts = json.load(f)
    match = get_close_matches(contact.lower(), contacts.keys(), n=1, cutoff=0.5)
    number = contacts[match[0]] if match else None
    if not number:
        return f"Not sent. No contact named {contact}."

    if input(f"Send '{message}' to {contact}? (y/n): ").lower() != "y":
        return "Not sent. User cancelled."

    os.startfile(f"whatsapp://send?phone={number}&text={quote(message)}")
    time.sleep(6)
    if "WhatsApp" not in (pyautogui.getActiveWindowTitle() or ""):
        return "Not sent. WhatsApp was not in front."
    pyautogui.press("enter")
    return "Pressed Enter in WhatsApp; check that the message went."


TOOLS.update({"open_youtube": open_youtube, "send_whatsapp": send_whatsapp})