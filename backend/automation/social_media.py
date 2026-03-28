import webbrowser
import urllib.parse
import subprocess
import time
import os

class SocialMediaBot:
    def __init__(self):
        pass

    def _open_whatsapp_desktop(self) -> bool:
        """Try to open WhatsApp Desktop app. Returns True if successful."""
        try:
            # Try launching WhatsApp Desktop (installed from Microsoft Store / standalone)
            whatsapp_paths = [
                r"C:\Users\DELL\AppData\Local\WhatsApp\WhatsApp.exe",
                r"C:\Program Files\WindowsApps\WhatsApp.exe",
                r"C:\Users\DELL\AppData\Local\Programs\WhatsApp\WhatsApp.exe",
            ]
            for path in whatsapp_paths:
                if os.path.exists(path):
                    subprocess.Popen([path])
                    time.sleep(4)
                    return True
            # Try via Windows start command
            result = subprocess.run("where whatsapp", shell=True, capture_output=True, text=True)
            if result.stdout.strip():
                os.system("start whatsapp")
                time.sleep(4)
                return True
            # Try Microsoft Store URI
            os.system("start whatsapp:")
            time.sleep(3)
            return True
        except Exception as e:
            print(f"[WhatsApp] Desktop launch failed: {e}")
            return False

    def send_whatsapp_message(self, contact: str, message: str) -> str:
        """
        Send a WhatsApp message:
        - If contact is a phone number → use wa.me link
        - If contact is a name → open WhatsApp Desktop and use keyboard automation
        """
        import pyautogui

        # Check if contact is a phone number
        cleaned = contact.replace("+", "").replace(" ", "").replace("-", "")
        if cleaned.isdigit():
            encoded = urllib.parse.quote(message)
            url = f"https://wa.me/{cleaned}?text={encoded}"
            webbrowser.open(url)
            return f"✅ WhatsApp Web opened — message pre-filled for {contact}"

        # It's a name — use WhatsApp Desktop with keyboard automation
        opened = self._open_whatsapp_desktop()
        if not opened:
            # Fallback to WhatsApp Web
            webbrowser.open("https://web.whatsapp.com/")
            return f"⚠️ WhatsApp Desktop not found. Opened WhatsApp Web — search for {contact} manually."

        try:
            time.sleep(3)  # Let WhatsApp fully load
            # Press Ctrl+Alt+N or Ctrl+F to open new chat / search
            pyautogui.hotkey('ctrl', 'f')
            time.sleep(1)
            pyautogui.write(contact, interval=0.08)
            time.sleep(2)
            pyautogui.press('enter')  # Open the first result
            time.sleep(1)
            pyautogui.write(message, interval=0.05)
            time.sleep(0.5)
            pyautogui.press('enter')  # Send message
            return f"✅ Message '{message}' sent to {contact} on WhatsApp!"
        except Exception as e:
            return f"⚠️ WhatsApp automation failed: {e}. Try typing the message manually."

    def make_whatsapp_call(self, contact: str) -> str:
        """Open WhatsApp Desktop and call a contact."""
        import pyautogui
        self._open_whatsapp_desktop()
        try:
            time.sleep(3)
            pyautogui.hotkey('ctrl', 'f')
            time.sleep(1)
            pyautogui.write(contact, interval=0.08)
            time.sleep(2)
            pyautogui.press('enter')
            time.sleep(1)
            # Alt+V = WhatsApp Desktop voice call
            pyautogui.hotkey('alt', 'v')
            return f"✅ Calling {contact} on WhatsApp..."
        except Exception as e:
            return f"⚠️ Call automation failed: {e}"

    def post_linkedin(self, content: str) -> str:
        """Open LinkedIn feed in browser."""
        webbrowser.open("https://www.linkedin.com/feed/")
        return f"✅ LinkedIn opened — write your post: '{content[:80]}'"

    def open_instagram(self) -> str:
        webbrowser.open("https://www.instagram.com/")
        return "✅ Instagram opened"

    def open_twitter(self) -> str:
        webbrowser.open("https://twitter.com/")
        return "✅ Twitter/X opened"
