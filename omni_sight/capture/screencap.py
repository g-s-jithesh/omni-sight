import mss
import numpy as np
import time
import pygetwindow as gw
import logging

logger = logging.getLogger(__name__)

class ScreenCaptureEngine:
    def __init__(self, fps=10, target_window_mode=True):
        self.sct = mss.mss()
        self.monitor = self.sct.monitors[1] # fallback
        self.fps = fps
        self.delay = 1.0 / self.fps
        self.target_window_mode = target_window_mode
        
    def capture_frame(self):
        """Returns a numpy array of the screen (BGR)."""
        box = self.monitor
        
        # Phase 15: Target active window clipping
        if self.target_window_mode:
            try:
                active_window = gw.getActiveWindow()
                if active_window and active_window.title:
                    # Clip the MSS capture rectangle exactly to the active window bounding box
                    box = {
                        "top": active_window.top,
                        "left": active_window.left,
                        "width": active_window.width,
                        "height": active_window.height,
                    }
            except Exception as e:
                pass # fallback to full monitor

        try:
            sct_img = self.sct.grab(box)
            # Convert to numpy array (BGRA to BGR)
            frame = np.array(sct_img)[:, :, :3]
            return frame
        except Exception as e:
            # If the window is minimized or invalid, mss grab fails. Fallback.
            logger.debug("Failed to grab foreground window. Yielding empty.")
            return None
