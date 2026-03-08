"""
ui/styles.py
Definitions for dark and light QSS stylesheets.
"""

def get_style(theme: str) -> str:
    """Return QSS string for 'dark' or 'light'."""
    
    # Common base styles
    common = """
        * {
            font-family: 'Segoe UI', 'Helvetica Neue', Arial;
            font-size: 14px;
        }
        QMainWindow {
            background-color: @BG@;
        }
        QTabWidget::pane {
            border: 1px solid @BORDER@;
            background-color: @BG@;
            border-radius: 4px;
        }
        QTabBar::tab {
            background-color: @TAB_BG@;
            color: @TAB_FG@;
            padding: 10px 20px;
            border: 1px solid @BORDER@;
            border-bottom: none;
            border-top-left-radius: 4px;
            border-top-right-radius: 4px;
            margin-right: 2px;
        }
        QTabBar::tab:selected {
            background-color: @BG@;
            color: @ACCENT@;
            font-weight: bold;
            border-bottom: 2px solid @BG@;
        }
        QTabBar::tab:hover:!selected {
            background-color: @HOVER@;
        }
        QLabel {
            color: @FG@;
        }
        QGroupBox {
            border: 1px solid @BORDER@;
            border-radius: 6px;
            margin-top: 15px;
            font-weight: bold;
            color: @FG_MUTED@;
            background-color: @CARD_BG@;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            subcontrol-position: top left;
            padding: 0 5px;
            color: @ACCENT@;
        }
        QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox {
            background-color: @INPUT_BG@;
            color: @FG@;
            border: 1px solid @BORDER@;
            border-radius: 4px;
            padding: 6px;
        }
        QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus {
            border: 1px solid @ACCENT@;
        }
        QPushButton {
            background-color: @BTN_BG@;
            color: @BTN_FG@;
            border: none;
            border-radius: 4px;
            padding: 8px 16px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: @BTN_HOVER@;
        }
        QPushButton:pressed {
            background-color: @BTN_PRESSED@;
        }
        QPushButton[class="Primary"] {
            background-color: @ACCENT@;
            color: white;
        }
        QPushButton[class="Primary"]:hover {
            background-color: @ACCENT_HOVER@;
        }
        QTableWidget {
            background-color: @CARD_BG@;
            color: @FG@;
            border: 1px solid @BORDER@;
            gridline-color: @BORDER@;
        }
        QHeaderView::section {
            background-color: @TAB_BG@;
            color: @FG@;
            padding: 5px;
            border: 1px solid @BORDER@;
            font-weight: bold;
        }
        QStatusBar {
            background-color: @CARD_BG@;
            color: @FG_MUTED@;
            border-top: 1px solid @BORDER@;
        }
        QMenuBar {
            background-color: @CARD_BG@;
            color: @FG@;
        }
        QMenuBar::item:selected {
            background-color: @HOVER@;
        }
        QMenu {
            background-color: @CARD_BG@;
            color: @FG@;
            border: 1px solid @BORDER@;
        }
        QMenu::item:selected {
            background-color: @ACCENT@;
            color: white;
        }
    """
    
    # Tokens
    if theme == "dark":
        tokens = {
            "@BG@": "#121212",
            "@CARD_BG@": "#1e1e1e",
            "@TAB_BG@": "#2c2c2c",
            "@INPUT_BG@": "#2c2c2c",
            "@HOVER@": "#333333",
            "@BORDER@": "#3d3d3d",
            "@FG@": "#e0e0e0",
            "@FG_MUTED@": "#9e9e9e",
            "@TAB_FG@": "#9e9e9e",
            "@ACCENT@": "#4CAF50",         # Green material
            "@ACCENT_HOVER@": "#45a049",
            "@BTN_BG@": "#333333",
            "@BTN_FG@": "#ffffff",
            "@BTN_HOVER@": "#424242",
            "@BTN_PRESSED@": "#212121"
        }
    else:
        tokens = {
            "@BG@": "#f5f5f5",
            "@CARD_BG@": "#ffffff",
            "@TAB_BG@": "#e0e0e0",
            "@INPUT_BG@": "#ffffff",
            "@HOVER@": "#e8e8e8",
            "@BORDER@": "#cccccc",
            "@FG@": "#212121",
            "@FG_MUTED@": "#616161",
            "@TAB_FG@": "#616161",
            "@ACCENT@": "#2E7D32",         # Dark Green material
            "@ACCENT_HOVER@": "#1b5e20",
            "@BTN_BG@": "#e0e0e0",
            "@BTN_FG@": "#000000",
            "@BTN_HOVER@": "#d5d5d5",
            "@BTN_PRESSED@": "#bdbdbd"
        }
        
    style = common
    for k, v in tokens.items():
        style = style.replace(k, v)
        
    return style
