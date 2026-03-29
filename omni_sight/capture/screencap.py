import mss
import numpy as np
import time

class ScreenCaptureEngine:
    def __init__(self, fps=10):
        self.sct = mss.mss()
        # Grab primary monitor dimensions
        # self.sct.monitors[0] is a dict of all monitors together
        # self.sct.monitors[1] is the first monitor.
        self.monitor = self.sct.monitors[1]
        self.fps = fps
        self.delay = 1.0 / self.fps
        
    def capture_frame(self):
        """Returns a numpy array of the screen (BGR)."""
        sct_img = self.sct.grab(self.monitor)
        
        # Convert to numpy array (BGRA)
        frame = np.array(sct_img)
        
        # We usually only need BGR for OpenCV
        # This creates a view or copy depending on memory, slicing usually is O(1) in numpy
        frame_bgr = frame[:, :, :3]
        return frame_bgr
