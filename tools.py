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
import subprocess
from pathlib import Path


def list_files(folder: str) -> str:
    """List files and folders inside a given folder.

    Args:
        folder: full path, e.g. D:\\AI\\local-jarvis
    """
    p = Path(folder)
    if not p.is_dir():
        return f"Not found: {folder}"
    items = [f"{'[dir] ' if x.is_dir() else ''}{x.name}" for x in p.iterdir()]
    return "\n".join(items[:50]) or "Empty folder"


def search_files(name: str, root: str = "D:\\") -> str:
    """Search for files whose name contains the given text.

    Args:
        name: text to search for in the file name
        root: folder to search under, defaults to D:
    """
    matches = []
    for p in Path(root).rglob(f"*{name}*"):
        matches.append(str(p))
        if len(matches) >= 20:
            break
    return "\n".join(matches) or "No matches found"


def open_file(path: str) -> str:
    """Open a file with its default app.

    Args:
        path: full file path
    """
    if not Path(path).is_file():
        return f"Not found: {path}"
    os.startfile(path)
    return f"Opened {path}"


def open_folder(path: str) -> str:
    """Open a folder in File Explorer.

    Args:
        path: full folder path
    """
    if not Path(path).is_dir():
        return f"Not found: {path}"
    subprocess.run(["explorer", path])
    return f"Opened {path}"


def read_text_file(path: str) -> str:
    """Read the contents of a text file (.txt, .md, .py, .json etc).

    Args:
        path: full file path
    """
    p = Path(path)
    if not p.is_file():
        return f"Not found: {path}"
    if p.stat().st_size > 200_000:
        return "File too large to read this way"
    return p.read_text(encoding="utf-8", errors="ignore")[:3000]


TOOLS.update({
    "list_files": list_files,
    "search_files": search_files,
    "open_file": open_file,
    "open_folder": open_folder,
    "read_text_file": read_text_file,
})