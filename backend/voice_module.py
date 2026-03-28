import pyttsx3
import speech_recognition as sr
import threading
import time

class VoiceModule:
    def __init__(self, command_callback=None):
        self.command_callback = command_callback
        self.listening = False
        self.recognizer = sr.Recognizer()
        # Reduce aggressiveness settings for better recognition
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.8
        
        # Init TTS engine in a thread-safe way
        self._tts_lock = threading.Lock()
        self._init_tts()

    def _init_tts(self):
        """Initialize text-to-speech engine."""
        try:
            self.engine = pyttsx3.init()
            voices = self.engine.getProperty('voices')
            # Set rate and volume for clarity
            self.engine.setProperty('rate', 175)
            self.engine.setProperty('volume', 1.0)
            if len(voices) > 1:
                self.engine.setProperty('voice', voices[1].id)
            print("[TTS] Voice engine ready ✅")
        except Exception as e:
            print(f"[TTS] Init failed: {e}")
            self.engine = None

    def speak(self, text: str):
        """Convert text to speech — runs in a background thread to avoid blocking."""
        print(f"🔊 Phoenix: {text}")
        if not self.engine:
            print("[TTS] Engine not available")
            return
        def _speak():
            with self._tts_lock:
                try:
                    self.engine.say(text)
                    self.engine.runAndWait()
                except Exception as e:
                    print(f"[TTS] Speak error: {e}")
                    # Reinitialize engine on failure
                    self._init_tts()
        t = threading.Thread(target=_speak, daemon=True)
        t.start()

    def _get_microphone(self):
        """List available mics and return the best one."""
        try:
            mic_list = sr.Microphone.list_microphone_names()
            print(f"[Voice] Available microphones: {mic_list}")
            # Try to find a good mic (prefer ones with 'micro' or 'input' in name)
            for i, name in enumerate(mic_list):
                if any(keyword in name.lower() for keyword in ['micro', 'input', 'headset', 'usb']):
                    print(f"[Voice] Using microphone: {name} (index {i})")
                    return sr.Microphone(device_index=i)
            # Default to system default mic
            print(f"[Voice] Using default microphone: {mic_list[0] if mic_list else 'default'}")
            return sr.Microphone()
        except Exception as e:
            print(f"[Voice] Mic detection error: {e}. Using default.")
            return sr.Microphone()

    def listen_continuously(self):
        """Continuous background listening loop with real microphone."""
        try:
            mic = self._get_microphone()
            with mic as source:
                print("[Voice] Calibrating for ambient noise (1 sec)...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                print("[Voice] ✅ Ready — speak clearly near your microphone.")
                self.speak("Phoenix AI is ready. I'm listening.")
                
                while self.listening:
                    try:
                        print("[Voice] 🎤 Waiting for speech...")
                        audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=12)
                        print("[Voice] Processing speech...")
                        text = self.recognizer.recognize_google(audio, language="en-IN")
                        text = text.strip()
                        if text:
                            print(f"🗣️ You said: {text}")
                            self.speak(f"Processing: {text}")
                            if self.command_callback:
                                self.command_callback(text)
                    except sr.WaitTimeoutError:
                        # No speech detected — keep looping silently
                        pass
                    except sr.UnknownValueError:
                        print("[Voice] Could not understand — please speak more clearly")
                    except sr.RequestError as e:
                        print(f"[Voice] Google API error: {e}. Check internet connection.")
                        time.sleep(2)
                    except Exception as e:
                        print(f"[Voice] Unexpected error: {e}")
                        time.sleep(1)
                        
        except Exception as e:
            print(f"[Voice] CRITICAL — Cannot access microphone: {e}")
            print("[Voice] Make sure your microphone is plugged in and allowed in Windows settings.")

    def start_listening(self):
        """Start voice listening in background thread."""
        self.listening = True
        t = threading.Thread(target=self.listen_continuously, daemon=True)
        t.start()
        print("[Voice] Listening thread started")
        
    def stop_listening(self):
        """Stop voice listening."""
        self.listening = False
        self.speak("Voice off. Standing by.")
        print("[Voice] Listening stopped")
