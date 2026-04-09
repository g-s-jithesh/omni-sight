import sys
import time
import threading
import logging
from concurrent.futures import ThreadPoolExecutor

from PyQt6.QtWidgets import QApplication

from omni_sight.config import Config
from omni_sight.capture.screencap import ScreenCaptureEngine
from omni_sight.analyzer.vcd_engine import VisualChangeDetector
from omni_sight.analyzer.debouncer import RateLimiter
from omni_sight.analyzer.ocr_engine import OCREngine
from omni_sight.ai.gemini_client import GeminiClient
from omni_sight.ui.overlay import TransparentOverlay

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger("OmniSight")

class OmniSightApp:
    def __init__(self):
        self.qapp = QApplication(sys.argv)
        self.overlay = TransparentOverlay()
        self.overlay.setup_geometry()
        
        self.engine = ScreenCaptureEngine(fps=Config.FPS_TARGET)
        self.detector = VisualChangeDetector()
        self.ocr_engine = OCREngine()
        self.rate_limiter = RateLimiter()
        self.ai_client = GeminiClient()
        
        self.executor = ThreadPoolExecutor(max_workers=3)
        self.running = True
        
        # Temporal Sliding Window (Phase 14)
        self.history = []
        
    def start(self):
        # Ensure smooth application shutdown
        self.qapp.aboutToQuit.connect(self.shutdown)
        
        # Start capture loop in background thread pool to avoid GIL lock & UI Stutter
        self.executor.submit(self.capture_loop)
        
        # Show initial overlay status
        self.overlay.signals.update_text.emit("Omni-Sight Online. Waiting for structural shifts...")
        
        # Execute PyQt main event loop on the main thread
        sys.exit(self.qapp.exec())
        
    def capture_loop(self):
        logger.info("Background Vision Engine Started (Zero-Freeze active).")
        while self.running:
            try:
                # Fast capture via mss
                frame = self.engine.capture_frame()
                
                # Fast AbsDiff analysis
                if self.detector.detect_change(frame):
                    # Rate limiting protection
                    if self.rate_limiter.should_trigger():
                        logger.info("Meaningful shift detected. Rate limit cleared. Querying Multimodal AI...")
                        self.overlay.signals.update_text.emit("Analyzing visual paradigm shift...")
                        
                        # Phase 13: Local OCR Augmentation
                        ocr_text = self.ocr_engine.extract_text(frame)
                        
                        # Fetch the last 3 events for temporal context
                        context_history = list(self.history)[-3:]
                        
                        # Dispatch expensive network IO to worker thread
                        self.executor.submit(
                            self.ai_client.async_analyze_frame, 
                            frame, 
                            ocr_text, 
                            context_history, 
                            self.on_ai_response
                        )
                        
                # Yield to OS dynamically 
                time.sleep(self.engine.delay)
            except Exception as e:
                logger.error(f"Capture loop error: {e}")
                time.sleep(1)

    def on_ai_response(self, text):
        logger.info(f"AI Responded: {text}")
        
        # Append to sliding memory (Phase 14)
        self.history.append(text)
        if len(self.history) > 10:
            self.history.pop(0)
            
        # Safely emit to the main thread UI
        self.overlay.signals.update_text.emit(text)

    def shutdown(self):
        logger.info("Shutting down Omni-Sight...")
        self.running = False
        self.executor.shutdown(wait=False)

if __name__ == "__main__":
    app_instance = OmniSightApp()
    app_instance.start()
