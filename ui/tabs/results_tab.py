"""
ui/tabs/results_tab.py
Tab 2: Crop Recommendations, Risks, Advices & Visualizations
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, 
    QLabel, QScrollArea, QFrame, QSizePolicy
)
from PyQt6.QtCore import Qt
from ui.widgets import TitleLabel, SimpleCard, MatplotlibCanvas

class ResultsTab(QWidget):
    def __init__(self):
        super().__init__()
        self._setup_ui()
        self.is_dark_theme = False
        
    def _setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Use a scroll area for results since they can be lengthy
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        
        container = QWidget()
        self.layout = QVBoxLayout(container)
        self.layout.setContentsMargins(20, 20, 20, 20)
        self.layout.setSpacing(20)
        
        # Placeholder
        self.placeholder = QLabel("Run an analysis from the Input tab to see recommendations and risks here.")
        self.placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.placeholder.setStyleSheet("color: #757575; font-size: 16px; font-style: italic;")
        self.layout.addWidget(self.placeholder)
        
        # Content frame (hidden initially)
        self.content_w = QWidget()
        self.content_lay = QGridLayout(self.content_w)
        self.content_lay.setContentsMargins(0, 0, 0, 0)
        self.content_lay.setSpacing(15)
        self.content_w.hide()
        
        # 1. Weather Risk Card (Top Left)
        self.risk_card = SimpleCard("⚠️ Weather Risk & Irrigation")
        self.lbl_risk_level = QLabel()
        self.lbl_risk_level.setStyleSheet("font-size: 18px; font-weight: bold;")
        self.lbl_warnings = QLabel()
        self.lbl_warnings.setWordWrap(True)
        self.lbl_irrigation = QLabel()
        self.lbl_irrigation.setWordWrap(True)
        
        self.risk_card.layout.addWidget(self.lbl_risk_level)
        self.risk_card.layout.addWidget(QLabel("<b>Warnings:</b>"))
        self.risk_card.layout.addWidget(self.lbl_warnings)
        self.risk_card.layout.addWidget(QLabel("<b>Irrigation Advice:</b>"))
        self.risk_card.layout.addWidget(self.lbl_irrigation)
        self.risk_card.layout.addStretch()
        
        self.content_lay.addWidget(self.risk_card, 0, 0)
        
        # 2. Risk Meter Visualization (Top Right)
        self.meter_card = SimpleCard("Risk Meter")
        self.canvas_gauge = MatplotlibCanvas(width=3, height=2.5)
        self.meter_card.layout.addWidget(self.canvas_gauge)
        
        self.content_lay.addWidget(self.meter_card, 0, 1)
        
        # 3. Crop Recommendations (Bottom Left/Middle)
        self.crop_card = SimpleCard("🌱 Top Crop Recommendations")
        self.lbl_crops = QLabel()
        self.lbl_crops.setWordWrap(True)
        # Use Rich Text for bold labels inside
        self.lbl_crops.setTextFormat(Qt.TextFormat.RichText)
        self.crop_card.layout.addWidget(self.lbl_crops)
        self.crop_card.layout.addStretch()
        
        self.content_lay.addWidget(self.crop_card, 1, 0)
        
        # 4. Bar Chart Visualization (Bottom Right)
        self.chart_card = SimpleCard("Suitability Scores")
        self.canvas_bar = MatplotlibCanvas(width=4, height=3)
        self.chart_card.layout.addWidget(self.canvas_bar)
        
        self.content_lay.addWidget(self.chart_card, 1, 1)
        
        # Set stretch factors
        self.content_lay.setColumnStretch(0, 1)
        self.content_lay.setColumnStretch(1, 1)
        
        self.layout.addWidget(self.content_w)
        self.layout.addStretch()
        
        scroll.setWidget(container)
        main_layout.addWidget(scroll)
        self.setLayout(main_layout)

    def set_theme(self, is_dark: bool):
        """Update matplotlib charts for theme."""
        self.is_dark_theme = is_dark
        self.canvas_gauge.set_theme_colors(is_dark)
        self.canvas_bar.set_theme_colors(is_dark)

    def display_results(self, data: dict):
        self.placeholder.hide()
        self.content_w.show()
        
        # Update Weather Risk (data handles warning text)
        risk = data.get("risk", {})
        rl = risk.get("risk_level", "Unknown")
        sc = risk.get("risk_score", 0)
        
        color = "#F44336" if rl == "High" else "#FF9800" if rl == "Medium" else "#4CAF50"
        self.lbl_risk_level.setText(f"Level: <span style='color:{color}'>{rl}</span> ({sc}/100)")
        
        warns = risk.get("warnings", [])
        if warns:
            self.lbl_warnings.setText("\n".join(f"• {w}" for w in warns))
        else:
            self.lbl_warnings.setText("None")
            
        self.lbl_irrigation.setText(risk.get("irrigation", "N/A"))
        
        # Update Risk Meter
        self.canvas_gauge.plot_gauge(sc)
        
        # Update Crop Recommendations
        crops = data.get("crops", [])
        if not crops:
            self.lbl_crops.setText("<i>No suitable crops found for the given conditions. Try adjusting weather bounds.</i>")
            self.canvas_bar.axes.clear()
            self.canvas_bar.draw()
        else:
            html = ""
            names = []
            scores = []
            
            for i, c in enumerate(crops[:4], 1): # Top 4
                cname = c['crop']
                scr = c['score']
                html += f"<b>{i}. {cname} ({scr}%)</b> - Yield: {c.get('expected_yield')}<br>"
                html += f"<span style='color:#757575;'>Rotation: {', '.join(c.get('rotation',[]))}</span><br>"
                html += f"<i>{c.get('reason')}</i><br><br>"
                
                names.append(cname)
                scores.append(scr)
                
            self.lbl_crops.setText(html)
            self.canvas_bar.plot_bar(names, scores)
            
    def reset_view(self):
        self.content_w.hide()
        self.placeholder.show()
        self.canvas_gauge.axes.clear()
        self.canvas_bar.axes.clear()
        self.canvas_gauge.draw()
        self.canvas_bar.draw()
