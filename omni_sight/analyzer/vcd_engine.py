import cv2
import numpy as np
from omni_sight.config import Config

class VisualChangeDetector:
    def __init__(self):
        self.prev_gray = None
        self.ssim_threshold = Config.VCD_SSIM_THRESHOLD
        self.pixel_diff_threshold = Config.VCD_PIXEL_DIFF_THRESHOLD
        
    def detect_change(self, frame_bgr):
        """
        Returns True if a meaningful structural change is detected, False otherwise.
        """
        if frame_bgr is None:
            return False
            
        # Convert to grayscale for faster comparison
        gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
        
        if self.prev_gray is None:
            self.prev_gray = gray
            return True # Initial frame counts as a change
            
        # Optimization: use absolute difference instead of SSIM for speed
        # For an expert pipeline, we want zero-freeze. SSIM is slow on large images.
        diff = cv2.absdiff(self.prev_gray, gray)
        
        # Threshold the difference (ignore minor noise)
        _, thresh = cv2.threshold(diff, 30, 255, cv2.THRESH_BINARY)
        
        # Count non-zero pixels
        non_zero_count = np.count_nonzero(thresh)
        total_pixels = gray.size
        
        ratio = non_zero_count / total_pixels
        
        # Update prev frame
        self.prev_gray = gray
        
        if ratio > self.pixel_diff_threshold:
            print(f"[VCD Engine] Meaningful change detected. Diff Ratio: {ratio*100:.2f}%")
            return True
            
        return False
