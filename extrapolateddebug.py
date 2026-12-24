# extrapolateddebug.py
# https://github.com/ExtrapolatedFrame/extrapolated-debug

from datetime import datetime

class debug:
    initialised = False

    @classmethod
    def init(cls, enabled=True, show_timestamps=True, show_debug_text=True):
        """Initalise Extrapolated-Debug to prevent any errors at runtime."""
        cls.initialised = True

        cls.enabled = enabled
        cls.show_timestamps = show_timestamps
        cls.show_debug_text = show_debug_text

    @classmethod
    def ignore_me_check_initialisation(cls):
        if not cls.initialised:
            raise RuntimeError("extrapolated debug needs initialisation; read the github for correct usage! https://github.com/ExtrapolatedFrame/extrapolated-debug")

    @classmethod
    def warn(cls, message, color_rgb=(255,0,0), suffix="WARN", indicator="!", show_timestamp=None, important=True):
        """Simple warn function, default color is red."""
        cls.ignore_me_check_initialisation()

        if not cls.enabled:
            return

        if not cls.show_debug_text and not important:
            # return if debug text isn't shown, and isn't important.
            return
    
        r,g,b = color_rgb
        timestamp = datetime.now().strftime("%M:%S:%f")[:-3]
        if cls.show_timestamps and not show_timestamp or show_timestamp:
            print(f"\033[38;2;{r};{g};{b}m[{indicator}] [{timestamp}] {suffix}: {message}\033[0m")
        else:
            print(f"\033[38;2;{r};{g};{b}m[{indicator}] {suffix}: {message}\033[0m")

    @classmethod
    def info(cls, message, color_rgb=(255,255,0), suffix="INFO", indicator="i", show_timestamp=None, important=False): 
        """Simple info function, default color is yellow."""
        cls.ignore_me_check_initialisation()
      
        if not cls.enabled:
            return

        if not cls.show_debug_text and not important:
            # return if debug text isn't shown, and isn't important.
            return
           
        r,g,b = color_rgb
        timestamp = datetime.now().strftime("%M:%S:%f")[:-3]
        if cls.show_timestamps and not show_timestamp or show_timestamp:
            print(f"\033[38;2;{r};{g};{b}m[{indicator}] [{timestamp}] {suffix}: {message}\033[0m")
        else:
            print(f"\033[38;2;{r};{g};{b}m[{indicator}] {suffix}: {message}\033[0m")

    @classmethod
    def divider(cls, title="", color_rgb=(255,255,255), dividing_letter="=", divider_length=50, end_caps=("|","|"), indicator=""):
        """Simple divider to easily separate different sections of the code."""
        cls.ignore_me_check_initialisation()
     
        r,g,b = color_rgb

        if int(divider_length) <= 10 or int(divider_length) > 500:
            divider_length = 50
            cls.warn("Bad divider length! Resetting to 50.")
        
        if len(end_caps) != 2:
            raise ValueError(f"end_caps must contain 2 items (start, end), got '{end_caps}'")
        
        divider_length = divider_length - len(end_caps) - len(title)

        if title:
            title = "[" + title + "]"
            divider_length -= 2

        odd_adder = ""
        if (divider_length + len(title)) % 2 != 0:
            odd_adder = dividing_letter
        
        half_divider = str(dividing_letter) * (int(divider_length) // 2)

        if not indicator == "": 
            indicator = "[" + indicator + "]"
        
        print(f"\033[38;2;{r};{g};{b}m{indicator}{end_caps[0]}{half_divider}{title}{half_divider+odd_adder}{end_caps[1]}\033[0m")
        
