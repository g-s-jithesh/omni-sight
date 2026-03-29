import time
from omni_sight.config import Config

class RateLimiter:
    def __init__(self):
        self.last_call_time = 0
        self.debounce_seconds = Config.DEBOUNCE_SECONDS
        
    def should_trigger(self):
        """Returns True if enough time has passed since the last API trigger."""
        current_time = time.time()
        if (current_time - self.last_call_time) > self.debounce_seconds:
            self.last_call_time = current_time
            return True
        return False
