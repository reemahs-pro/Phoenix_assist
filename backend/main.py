from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from datetime import datetime

# Local imports
from ai_engine import AIEngine
from voice_module import VoiceModule
from automation.social_media import SocialMediaBot
from automation.system_control import SystemController
from automation.browser_actions import BrowserActions

app = FastAPI(title="Phoenix AI Core Backend")

# Enable CORS for the React Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

ai_engine = AIEngine()
social_bot = SocialMediaBot()
system_bot = SystemController()
browser_bot = BrowserActions()
commands_log = []

# Instantiate the voice module
voice_module = VoiceModule(command_callback=lambda txt: process_command(txt, source="voice"))

class VoiceStateRequest(BaseModel):
    state: str # "start" or "stop"

class CommandRequest(BaseModel):
    text: str

def execute_action(intent: dict) -> str:
    """Automation Engine Router — routes intent to the correct handler."""
    action = intent.get("action")
    try:
        # ── SOCIAL MEDIA ──────────────────────────────────────────
        if action == "send_message":
            result = social_bot.send_whatsapp_message(
                intent.get('contact', 'Unknown'),
                intent.get('message', 'Hello!')
            )
            return result

        elif action == "post_social":
            result = social_bot.post_linkedin(intent.get('content', ''))
            return result

        # ── JOB APPLICATIONS ─────────────────────────────────────
        elif action == "apply_jobs":
            browser_bot.apply_for_internships()
            return f"✅ Navigated to Internshala — browse and apply for jobs"

        # ── SYSTEM CONTROL ────────────────────────────────────────
        elif action == "open_app":
            return system_bot.open_app(intent.get('app', ''))

        elif action == "play_media":
            return system_bot.play_on_youtube(intent.get('query', ''))

        elif action == "search_youtube":
            return system_bot.search_youtube(intent.get('query', ''))

        elif action == "search_google":
            return system_bot.search_google(intent.get('query', ''))

        elif action == "screenshot":
            return system_bot.take_screenshot()

        elif action == "type_text":
            return system_bot.type_text(intent.get('content', ''))

        elif action == "volume_up":
            return system_bot.volume_up()

        elif action == "volume_down":
            return system_bot.volume_down()

        elif action == "mute":
            return system_bot.mute()

        # ── COMMUNICATION ─────────────────────────────────────────
        elif action == "send_email":
            import webbrowser
            recipient = intent.get('recipient', '')
            subject = intent.get('subject', 'Hello')
            webbrowser.open(f"mailto:{recipient}?subject={subject}")
            return f"✅ Email composer opened for {recipient}"

        elif action == "call":
            contact = intent.get('contact', 'Unknown')
            return social_bot.make_whatsapp_call(contact)

        elif action == "whatsapp_call":
            contact = intent.get('contact', 'Unknown')
            return social_bot.make_whatsapp_call(contact)

        # ── UNKNOWN ───────────────────────────────────────────────
        elif action == "unknown_intent":
            return f"⚠️ I didn't understand: '{intent.get('original_text', '')}'. Try: 'open chrome', 'play music', 'search google for AI news'"

        else:
            return f"⚠️ Action '{action}' is not yet implemented."

    except Exception as e:
        return f"❌ Error executing '{action}': {str(e)}"

def process_command(text: str, source="text"):
    intent = ai_engine.parse_intent(text)
    print(f"\n[Processing Intent] => {intent}")
    
    result_message = execute_action(intent)
    
    log_entry = {
        "id": len(commands_log) + 1,
        "timestamp": datetime.now().isoformat(),
        "source": source,
        "command": text,
        "intent": intent,
        "action_result": result_message,
        "status": "success" if intent.get("action") != "unknown_intent" else "failed"
    }
    commands_log.append(log_entry)
    
    # Voice feedback
    try:
        voice_module.speak(result_message)
    except Exception:
        pass

    return log_entry

@app.get("/")
def health_check():
    return {"status": "Phoenix AI Backend Running ✅"}

@app.post("/api/command")
def handle_text_command(req: CommandRequest):
    """Handle text commands from the dashboard."""
    log = process_command(req.text, source="text")
    return {"status": "success", "data": log}

@app.post("/api/voice")
def handle_voice_state(req: VoiceStateRequest):
    """Toggle voice listening on/off."""
    if req.state == "start":
        voice_module.start_listening()
        return {"status": "Listening started"}
    else:
        voice_module.stop_listening()
        return {"status": "Listening stopped"}

@app.get("/api/logs")
def get_logs():
    return {"logs": commands_log[::-1]}

if __name__ == "__main__":
    print("🚀 Starting Phoenix AI Brain...")
    uvicorn.run(app, host="127.0.0.1", port=8000)
