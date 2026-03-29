import google.generativeai as genai
import cv2
import logging
from omni_sight.config import Config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class GeminiClient:
    def __init__(self):
        if not Config.GEMINI_API_KEY:
            logger.warning("GEMINI_API_KEY is not set. AI will run in mock mode.")
            self.api_key = None
        else:
            self.api_key = Config.GEMINI_API_KEY
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-2.5-flash')
            logger.info("Gemini 2.5 Flash initialized successfully.")

    def async_analyze_frame(self, frame_bgr, callback):
        """
        Sends frame to Gemini. Uses a callback to prevent UI freezing.
        In a real scenario, this runs in a thread pool.
        """
        if not self.api_key:
            # Mock mode
            callback("[AI Context] Structural change detected. Check your screen. (Mock Mode)")
            return
            
        try:
            # Convert OpenCV frame (BGR array) to an image format PIL can handle for Gemini
            success, buffer = cv2.imencode('.jpg', frame_bgr)
            if not success:
                logger.error("Failed to encode frame for API")
                return
                
            image_data = buffer.tobytes()
            image_parts = [
                {"mime_type": "image/jpeg", "data": image_data}
            ]
            
            prompt = """
            You are Omni-Sight, an expert desktop copilot.
            Analyze this screenshot of the user's screen.
            If they are writing code and there's an error/traceback, explain it concisely in 1 sentence.
            If they are playing a game like Genshin Impact and in combat, offer a quick 1-sentence tip.
            Otherwise, just give a very brief 1-sentence observation of what's happening.
            Keep it under 20 words.
            """
            
            response = self.model.generate_content([prompt, image_parts[0]])
            text = response.text.replace('\n', ' ').strip()
            callback(text)
            
        except Exception as e:
            logger.error(f"Gemini API Error: {e}")
            callback(f"Error connecting to AI: {e}")
