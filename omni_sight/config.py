import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    
    # Screen Capture Settings
    FPS_TARGET = 10 # Since we don't want to kill the CPU, 10 FPS is good for structural analysis
    
    # OpenCV VCD Thresholds
    VCD_SSIM_THRESHOLD = 0.85 # Structural similarity index drop threshold
    VCD_PIXEL_DIFF_THRESHOLD = 0.05 # 5% of pixels changed
    
    # AI Rate Limiting
    MAX_API_CALLS_PER_MINUTE = 15
    DEBOUNCE_SECONDS = 4
