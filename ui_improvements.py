# ui_improvements.py
class ColorfulUI:
    COLORS = {
        'red': '\033[91m',
        'green': '\033[92m',
        'yellow': '\033[93m',
        'blue': '\033[94m',
        'purple': '\033[95m',
        'cyan': '\033[96m',
        'white': '\033[97m',
        'end': '\033[0m'
    }
    
    def print_success(self, text):
        print(f"{self.COLORS['green']}✅ {text}{self.COLORS['end']}")
    
    def print_error(self, text):
        print(f"{self.COLORS['red']}❌ {text}{self.COLORS['end']}")
    
    def print_achievement(self, text):
        print(f"{self.COLORS['yellow']}🏆 {text}{self.COLORS['end']}")