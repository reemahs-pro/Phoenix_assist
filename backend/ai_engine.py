import re

class AIEngine:
    def __init__(self):
        pass
        
    def _extract_after(self, text: str, keywords: list) -> str:
        """Extract the text that comes after any of the given keywords."""
        for kw in keywords:
            if kw in text:
                idx = text.find(kw) + len(kw)
                return text[idx:].strip().strip(".,!?")
        return ""

    def parse_intent(self, text: str) -> dict:
        """
        Parses natural language voice/text command into a structured intent.
        Handles flexible, conversational phrasing.
        """
        text = text.lower().strip()

        # ── WHATSAPP ──────────────────────────────────────────────────
        if "whatsapp" in text and ("send" in text or "message" in text or "msg" in text or "tell" in text or "text" in text or "hi" in text or "hello" in text):
            # Try to extract contact name: "send hi to john on whatsapp" or "whatsapp john hi"
            contact = "Unknown"
            message = "Hello!"
            to_match = re.search(r'\bto\s+([a-zA-Z]+)', text)
            if to_match:
                contact = to_match.group(1).capitalize()
            msg_match = re.search(r'"([^"]+)"', text)
            if msg_match:
                message = msg_match.group(1)
            elif "hi" in text:
                message = "Hi!"
            elif "hello" in text:
                message = "Hello!"
            return {
                "action": "send_message",
                "platform": "whatsapp",
                "contact": contact,
                "message": message
            }

        # ── LINKEDIN ──────────────────────────────────────────────────
        if "linkedin" in text and ("post" in text or "write" in text or "share" in text or "update" in text):
            content = self._extract_after(text, ["post on linkedin", "write on linkedin", "share on linkedin", "linkedin post", "linkedin"]) or "Exploring AI every day. #AI #Learning"
            return {
                "action": "post_social",
                "platform": "linkedin",
                "content": content
            }

        # ── JOB APPLICATIONS ─────────────────────────────────────────
        if ("apply" in text or "internship" in text or "job" in text) and ("internshala" in text or "apply" in text):
            return {
                "action": "apply_jobs",
                "platform": "internshala",
                "details": text
            }

        # ── PLAY MEDIA ────────────────────────────────────────────────
        if "play" in text or ("music" in text and "open" not in text):
            if "spotify" in text:
                platform = "spotify"
            else:
                platform = "youtube"
            query = text
            for word in ["play", "on youtube", "on spotify", "song", "songs", "music", "video"]:
                query = query.replace(word, "")
            query = query.strip().strip(".,!?") or "top songs"
            return {
                "action": "play_media",
                "platform": platform,
                "query": query
            }

        # ── YOUTUBE SEARCH ────────────────────────────────────────────
        if "youtube" in text and ("search" in text or "find" in text or "look" in text or "open" in text):
            query = text
            for word in ["search", "find", "look for", "on youtube", "youtube", "open"]:
                query = query.replace(word, "")
            query = query.strip() or ""
            if query:
                return {"action": "search_youtube", "query": query}
            return {"action": "open_app", "app": "youtube"}

        # ── GOOGLE SEARCH ─────────────────────────────────────────────
        if "google" in text and ("search" in text or "find" in text or "look" in text):
            query = text
            for word in ["search", "google", "find", "look for", "on"]:
                query = query.replace(word, "")
            return {"action": "search_google", "query": query.strip() or "latest news"}

        # ── EMAIL ─────────────────────────────────────────────────────
        if "email" in text or "mail" in text or "send mail" in text:
            to_match = re.search(r'\bto\s+([\w@.]+)', text)
            recipient = to_match.group(1) if to_match else "hr@example.com"
            return {
                "action": "send_email",
                "recipient": recipient,
                "subject": "Message from Phoenix AI"
            }

        # ── CALL ──────────────────────────────────────────────────────
        if "call" in text:
            name_match = re.search(r'\bcall\s+([a-zA-Z]+)', text)
            contact = name_match.group(1).capitalize() if name_match else "Unknown"
            return {"action": "call", "contact": contact}

        # ── SCREENSHOT ────────────────────────────────────────────────
        if "screenshot" in text or "screen shot" in text or "capture screen" in text:
            return {"action": "screenshot"}

        # ── VOLUME ────────────────────────────────────────────────────
        if "volume" in text or "mute" in text:
            if "up" in text or "increase" in text or "louder" in text:
                return {"action": "volume_up"}
            elif "down" in text or "decrease" in text or "lower" in text:
                return {"action": "volume_down"}
            elif "mute" in text:
                return {"action": "mute"}

        # ── OPEN APP (generic) ────────────────────────────────────────
        if "open" in text or "launch" in text or "start" in text:
            app = text
            for word in ["open", "launch", "start", "please", "can you", "hey", "phoenix", "the", "app", "application"]:
                app = app.replace(word, "")
            app = app.strip().strip(".,!?")
            if app:
                return {"action": "open_app", "app": app}

        # ── TYPE / DICTATE ────────────────────────────────────────────
        if "type" in text or "write" in text or "dictate" in text:
            content = self._extract_after(text, ["type", "write", "dictate"]) or text
            return {"action": "type_text", "content": content}

        # Fallback: treat any unmatched query as a google search
        return {"action": "search_google", "query": text}
