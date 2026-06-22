"""Voice Interface - STT, TTS, and real-time voice pipeline."""

import asyncio
from typing import Any, Callable, Optional


class VoiceConfig:
    """Voice interface configuration."""

    # Supported languages
    LANGUAGES = {
        "en": {"name": "English", "locale": "en-US"},
        "hi": {"name": "Hindi", "locale": "hi-IN"},
        "fr": {"name": "French", "locale": "fr-FR"},
    }

    def __init__(self, language: str = "en"):
        if language not in self.LANGUAGES:
            raise ValueError(f"Language {language} not supported. Use: {list(self.LANGUAGES.keys())}")
        self.language = language
        self.locale = self.LANGUAGES[language]["locale"]


class SpeechToText:
    """Real-time STT using faster-whisper."""

    def __init__(self, language: str = "en"):
        self.language = language
        try:
            from faster_whisper import WhisperModel
            self.model = WhisperModel("base", device="cpu", compute_type="float32")
        except ImportError:
            self.model = None
            print("[WARNING] faster-whisper not installed. STT disabled.")

    async def transcribe(self, audio_bytes: bytes) -> Optional[str]:
        """Transcribe audio to text."""
        if not self.model:
            return None

        try:
            # In production, save bytes to temp file and transcribe
            segments, _ = self.model.transcribe(audio_bytes, language=self.language)
            text = "".join([segment.text for segment in segments])
            return text.strip()
        except Exception as e:
            print(f"[STT Error] {e}")
            return None


class TextToSpeech:
    """Real-time TTS using Piper."""

    def __init__(self, language: str = "en", voice: str = "default"):
        self.language = language
        self.voice = voice
        try:
            import piper
            self.piper = piper
        except ImportError:
            self.piper = None
            print("[WARNING] piper-tts not installed. TTS disabled.")

    async def synthesize(self, text: str) -> Optional[bytes]:
        """Synthesize text to audio."""
        if not self.piper:
            return None

        try:
            # In production, use piper to synthesize
            # For now, return None
            return None
        except Exception as e:
            print(f"[TTS Error] {e}")
            return None


class VoicePipeline:
    """Real-time voice pipeline - Audio → STT → Agent → TTS → Audio."""

    def __init__(self, agent_execute_fn: Callable, language: str = "en"):
        self.config = VoiceConfig(language)
        self.stt = SpeechToText(language)
        self.tts = TextToSpeech(language)
        self.agent_execute = agent_execute_fn
        self.latency_ms = 0

    async def process_voice_input(self, audio_bytes: bytes) -> dict[str, Any]:
        """End-to-end voice processing: audio → text → agent → speech."""
        import time

        start_time = time.time()

        # Step 1: STT
        transcription = await self.stt.transcribe(audio_bytes)
        if not transcription:
            return {
                "success": False,
                "error": "STT failed",
                "transcription": None,
                "response_text": None,
                "response_audio": None,
                "latency_ms": 0,
            }

        # Step 2: Agent
        agent_result = await self.agent_execute(transcription)
        response_text = agent_result.get("text_response", "I didn't understand that.")

        # Step 3: TTS
        response_audio = await self.tts.synthesize(response_text)

        latency_ms = (time.time() - start_time) * 1000

        return {
            "success": True,
            "transcription": transcription,
            "response_text": response_text,
            "response_audio": response_audio,
            "latency_ms": round(latency_ms, 2),
        }

    def get_supported_languages(self) -> dict[str, str]:
        """Get list of supported languages."""
        return {
            code: info["name"]
            for code, info in VoiceConfig.LANGUAGES.items()
        }


class VoiceUI:
    """Voice UI components for Chainlit."""

    @staticmethod
    def create_mic_button_html() -> str:
        """Create HTML for mic button with transcription display."""
        return """
        <div style="padding: 12px; background: #f9f9f9; border-radius: 8px; margin: 12px 0;">
            <h4 style="margin: 0 0 8px 0;">🎤 Voice Input</h4>
            <div id="mic-status" style="padding: 8px; background: white; border-radius: 4px; margin: 8px 0; font-size: 12px;">
                <p><strong>Status:</strong> Ready</p>
                <p id="transcription-display" style="color: #666; margin: 4px 0;">Waiting for audio...</p>
            </div>
            <div style="display: flex; gap: 8px;">
                <button id="mic-start" style="padding: 8px 16px; background: #3498db; color: white; border: none; border-radius: 4px; cursor: pointer;">
                    🔴 Start Recording
                </button>
                <button id="mic-stop" style="padding: 8px 16px; background: #e74c3c; color: white; border: none; border-radius: 4px; cursor: pointer; display: none;">
                    ⏹️ Stop Recording
                </button>
            </div>
            <p style="font-size: 10px; color: #999; margin-top: 8px;">
                Supported: English, Hindi, French
            </p>
        </div>
        """

    @staticmethod
    def create_latency_badge(latency_ms: float) -> str:
        """Create latency performance badge."""
        color = "#d4edda" if latency_ms < 2000 else "#fff3cd" if latency_ms < 5000 else "#f8d7da"
        return f"""
        <div style="display: inline-block; background: {color}; padding: 4px 8px; border-radius: 4px; font-size: 11px; margin: 4px 0;">
            ⏱️ Latency: {latency_ms:.0f}ms
        </div>
        """
