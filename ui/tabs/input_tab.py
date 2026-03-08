"""
ui/tabs/input_tab.py
Tab 1: Input Farm Parameters
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, 
    QLabel, QLineEdit, QComboBox, QDoubleSpinBox, QSpacerItem, QSizePolicy
)
from PyQt6.QtCore import Qt, pyqtSignal
from ui.widgets import TitleLabel, ErrorLabel, SimpleCard, PrimaryButton

class InputTab(QWidget):
    # Signal emitted when Analyze is clicked with valid data:
    # args: dict of (location, soil, season, rain, temp, water_avail)
    analyze_requested = pyqtSignal(dict)
    
    def __init__(self):
        super().__init__()
        self._setup_ui()
        
    def _setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        
        # Header
        header = TitleLabel("📝 Farm Input Parameters")
        main_layout.addWidget(header)
        
        info = QLabel("Enter your local agricultural conditions to get AI-driven crop recommendations and weather risk analysis.")
        info.setWordWrap(True)
        info.setStyleSheet("color: #757575;")
        main_layout.addWidget(info)
        
        self.error_lbl = ErrorLabel()
        main_layout.addWidget(self.error_lbl)
        
        # Form Card
        card = SimpleCard("")
        form_layout = QGridLayout()
        form_layout.setSpacing(15)
        
        # Row 0: Location & Soil
        form_layout.addWidget(QLabel("Farm Location (City/Region):"), 0, 0)
        self.inp_loc = QLineEdit()
        self.inp_loc.setPlaceholderText("e.g. Pune, Maharashtra")
        form_layout.addWidget(self.inp_loc, 0, 1)
        
        form_layout.addWidget(QLabel("Soil Type:"), 0, 2)
        self.cmb_soil = QComboBox()
        self.cmb_soil.addItems(["Black", "Red", "Sandy", "Clay"])
        form_layout.addWidget(self.cmb_soil, 0, 3)
        
        # Row 1: Season & Water
        form_layout.addWidget(QLabel("Planting Season:"), 1, 0)
        self.cmb_season = QComboBox()
        self.cmb_season.addItems(["Kharif", "Rabi", "Summer"])
        form_layout.addWidget(self.cmb_season, 1, 1)
        
        form_layout.addWidget(QLabel("Water Availability:"), 1, 2)
        self.cmb_water = QComboBox()
        self.cmb_water.addItems(["Low", "Medium", "High"])
        # default to Medium
        self.cmb_water.setCurrentText("Medium")
        form_layout.addWidget(self.cmb_water, 1, 3)
        
        # Row 2: Rain & Temp
        form_layout.addWidget(QLabel("Expected Rainfall (mm):"), 2, 0)
        self.spin_rain = QDoubleSpinBox()
        self.spin_rain.setRange(0, 5000)
        self.spin_rain.setValue(800)
        self.spin_rain.setSingleStep(50)
        form_layout.addWidget(self.spin_rain, 2, 1)
        
        form_layout.addWidget(QLabel("Average Temperature (°C):"), 2, 2)
        self.spin_temp = QDoubleSpinBox()
        self.spin_temp.setRange(-20, 60)
        self.spin_temp.setValue(25)
        self.spin_temp.setSingleStep(1)
        form_layout.addWidget(self.spin_temp, 2, 3)
        
        card.layout.addLayout(form_layout)
        main_layout.addWidget(card)
        
        # Analyze Button
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        self.btn_analyze = PrimaryButton("🔍 Analyze Conditions")
        self.btn_analyze.setMinimumWidth(200)
        self.btn_analyze.clicked.connect(self._on_analyze)
        btn_layout.addWidget(self.btn_analyze)
        main_layout.addLayout(btn_layout)
        
        main_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))
        self.setLayout(main_layout)

    def _on_analyze(self):
        loc = self.inp_loc.text().strip()
        if not loc:
            self.error_lbl.show_error("Location is required.")
            return
            
        self.error_lbl.hide()
        data = {
            "location": loc,
            "soil": self.cmb_soil.currentText(),
            "season": self.cmb_season.currentText(),
            "water_avail": self.cmb_water.currentText(),
            "rain": self.spin_rain.value(),
            "temp": self.spin_temp.value()
        }
        self.analyze_requested.emit(data)
        
    def reset_form(self):
        self.inp_loc.clear()
        self.cmb_soil.setCurrentIndex(0)
        self.cmb_season.setCurrentIndex(0)
        self.cmb_water.setCurrentText("Medium")
        self.spin_rain.setValue(800)
        self.spin_temp.setValue(25)
        self.error_lbl.hide()
