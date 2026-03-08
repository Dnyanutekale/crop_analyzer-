"""
main.py
Application bootstrapper
"""

import sys
import ctypes
from PyQt6.QtWidgets import QApplication
from ui.app import CropAnalyzerApp

def enable_dpi():
    """Enable proper DPI scaling on Windows."""
    if sys.platform == "win32":
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1) # PROCESS_SYSTEM_DPI_AWARE
        except Exception:
            try:
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass

def main():
    enable_dpi()
    
    app = QApplication(sys.argv)
    app.setStyle("Fusion") # Cleaner cross-platform look
    
    window = CropAnalyzerApp()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
