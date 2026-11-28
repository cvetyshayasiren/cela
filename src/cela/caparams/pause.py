from cela.config import Config
class Pause:
    
    def __init__(self, paused: bool = False, message: str | None = None):
        self.paused: bool = paused
        self.warning: bool = False
        self.pause_string: str = self._make_pause_string(message)
    
    def pause(self, message: str | None = None): 
        self.paused = True
        self._set_pause_string(message)

    def pause_warning(self, message: str | None = None):
        self.pause(message=message)
        self.warning = True
        
    def unpause(self): 
        self.paused = False
        self.warning = False
        self.pause_string = ""
        
    def pause_toogle(self, value: bool | None = None):
        if value is not None:
            if value == True: self.pause()
            else: self.unpause()
        else:
            if self.paused: self.unpause()
            else: self.pause()

    def is_paused(self) -> bool: return self.paused
    def is_unpaused(self) -> bool: return not self.paused
    def is_warning(self) -> bool: return self.warning

    def clear_pause_message(self): 
        if self.paused: self.pause()

    def _set_pause_string(self, message: str | None):
        self.pause_string = self._make_pause_string(message)
    
    def _make_pause_string(self, message: str | None) -> str: 
        if not self.paused: return ""
        default = Config.DEFAULT_PAUSE_STRING
        if message is not None:
            return f"{default}[{message}]"
        return default