import os
import subprocess
import webbrowser
import time

class SystemController:
    def __init__(self):
        # Map of common app names to their Windows commands
        self.app_map = {
            "chrome": "start chrome",
            "google chrome": "start chrome",
            "browser": "start chrome",
            "notepad": "start notepad",
            "calculator": "start calc",
            "calc": "start calc",
            "paint": "start mspaint",
            "mspaint": "start mspaint",
            "word": "start winword",
            "excel": "start excel",
            "powerpoint": "start powerpnt",
            "outlook": "start outlook",
            "explorer": "start explorer",
            "file explorer": "start explorer",
            "files": "start explorer",
            "cmd": "start cmd",
            "command prompt": "start cmd",
            "terminal": "start cmd",
            "task manager": "start taskmgr",
            "settings": "start ms-settings:",
            "control panel": "start control",
            "camera": "start microsoft.windows.camera:",
            "clock": "start ms-clock:",
            "calendar": "start outlookcal:",
            "store": "start ms-windows-store:",
            "spotify": "start spotify",
            "whatsapp": "start whatsapp",
            "telegram": "start telegram",
            "youtube": "start chrome https://www.youtube.com",
            "google": "start chrome https://www.google.com",
            "gmail": "start chrome https://mail.google.com",
            "maps": "start chrome https://maps.google.com",
            "photos": "start ms-photos:",
            "sticky notes": "start stikynot",
            "snipping tool": "start snippingtool",
            "zoom": "start zoom",
            "teams": "start teams",
            "discord": "start discord",
            "vs code": "start code",
            "vscode": "start code",
            "visual studio code": "start code",
        }

    def open_app(self, app_name: str) -> str:
        """Open an application by name using real Windows commands."""
        if not app_name:
            return "No app name provided."
        
        app_lower = app_name.lower().strip()
        
        # Check the lookup table first
        for key, command in self.app_map.items():
            if key in app_lower or app_lower in key:
                try:
                    os.system(command)
                    return f"✅ Opened {app_name}"
                except Exception as e:
                    return f"⚠️ Could not open {app_name}: {e}"
        
        # Fallback: try to run the app directly
        try:
            subprocess.Popen(["start", app_lower], shell=True)
            return f"✅ Launched {app_name}"
        except Exception as e:
            return f"⚠️ Could not launch '{app_name}': {str(e)}"

    def play_on_youtube(self, query: str) -> str:
        """Open a YouTube search for the given query in the default browser."""
        if not query:
            query = "top music"
        url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
        webbrowser.open(url)
        return f"✅ Playing '{query}' on YouTube"

    def search_youtube(self, query: str) -> str:
        """Search YouTube for a query."""
        return self.play_on_youtube(query)

    def search_google(self, query: str) -> str:
        """Search Google for a query."""
        if not query:
            query = "latest news"
        url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        webbrowser.open(url)
        return f"✅ Searched Google for '{query}'"

    def take_screenshot(self) -> str:
        """Take a screenshot using the Windows Snipping Tool."""
        try:
            os.system("start snippingtool")
            return "✅ Snipping Tool opened — select an area to screenshot"
        except Exception as e:
            return f"⚠️ Screenshot failed: {e}"

    def type_text(self, content: str) -> str:
        """Type text using pyautogui (requires focused window)."""
        try:
            import pyautogui
            time.sleep(1)
            pyautogui.write(content, interval=0.05)
            return f"✅ Typed: '{content}'"
        except Exception as e:
            return f"⚠️ Could not type: {e}"

    def volume_up(self) -> str:
        try:
            import pyautogui
            pyautogui.press("volumeup", presses=5)
            return "✅ Volume increased"
        except Exception as e:
            return f"⚠️ Volume control failed: {e}"

    def volume_down(self) -> str:
        try:
            import pyautogui
            pyautogui.press("volumedown", presses=5)
            return "✅ Volume decreased"
        except Exception as e:
            return f"⚠️ Volume control failed: {e}"

    def mute(self) -> str:
        try:
            import pyautogui
            pyautogui.press("volumemute")
            return "✅ Audio muted/unmuted"
        except Exception as e:
            return f"⚠️ Mute failed: {e}"
