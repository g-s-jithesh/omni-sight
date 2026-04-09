import pytesseract
import cv2
import logging

logger = logging.getLogger(__name__)

class OCREngine:
    def __init__(self):
        # We assume tesseract is installed into the OS PATH. 
        # If not, users can map it via pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
        self.enabled = True

    def extract_text(self, frame_bgr):
        """Extracts rough text from a frame using Tesseract."""
        if not self.enabled:
            return ""
            
        try:
            # Convert to grayscale
            gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
            # Preprocessing: threshold to get clearer text boundaries
            _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY_INV)
            
            # psm 11: Sparse text. Find as much text as possible in no particular order.
            text = pytesseract.image_to_string(thresh, config='--psm 11')
            
            cleaned_text = " ".join(text.split())
            if len(cleaned_text) > 1000:
                # Truncate to save API tokens
                cleaned_text = cleaned_text[:1000] 
                
            if cleaned_text:
                logger.info(f"[OCR] Extracted {len(cleaned_text)} characters from frame.")
                
            return cleaned_text
        except Exception as e:
            logger.error(f"[OCR] Error extracting text (is Tesseract installed on your OS?): {e}")
            return ""
