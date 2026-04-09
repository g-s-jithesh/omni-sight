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

    def async_analyze_frame(self, frame_bgr, ocr_text, context_history, callback):
        """
        Sends frame to Gemini along with OCR extractions and temporal memory.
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
            
            # Format context history
            history_str = "\n".join([f"- Previous State: {h}" for h in context_history]) if context_history else "No previous history."
            
            prompt = f"""
            You are Omni-Sight, an expert desktop copilot.
            Analyze this screenshot of the user's screen. 
            
            [Context History (Temporal Sliding Window)]
            {history_str}
            
            [Local OCR Extraction Data]
            {ocr_text if ocr_text else "No text extracted."}
            
            Instructions:
            - If they are writing code and there's an error/traceback (refer to OCR text), explain it concisely in 1 sentence.
            - If they are playing a game like Genshin Impact and in combat, offer a quick 1-sentence tip.
            - Otherwise, just give a very brief 1-sentence observation of what changed compared to the 'Previous States' above.
            Keep it under 20 words.
            """
            
            response = self.model.generate_content([prompt, image_parts[0]])
            text = response.text.replace('\n', ' ').strip()
            callback(text)
            
        except Exception as e:
            logger.error(f"Gemini API Error: {e}")
            callback(f"Error connecting to AI: {e}")
