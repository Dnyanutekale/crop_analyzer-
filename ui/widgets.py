"""
ui/widgets.py
Custom reusable PyQt6 widgets including form elements and Matplotlib canvas.
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QFrame, QSizePolicy
)
from PyQt6.QtCore import Qt
import matplotlib
matplotlib.use("QtAgg")
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import numpy as np


class TitleLabel(QLabel):
    def __init__(self, text=""):
        super().__init__(text)
        self.setStyleSheet("font-size: 24px; font-weight: bold; color: #2E7D32;")
        self.setMargin(10)


class ErrorLabel(QLabel):
    def __init__(self, text=""):
        super().__init__(text)
        self.setStyleSheet("color: #f44336; font-size: 13px;")
        self.setWordWrap(True)
        self.hide()
        
    def show_error(self, msg: str):
        self.setText(msg)
        self.show()


class PrimaryButton(QPushButton):
    def __init__(self, text=""):
        super().__init__(text)
        self.setProperty("class", "Primary")
        self.setCursor(Qt.CursorShape.PointingHandCursor)


class SecondaryButton(QPushButton):
    def __init__(self, text=""):
        super().__init__(text)
        self.setCursor(Qt.CursorShape.PointingHandCursor)


class SimpleCard(QFrame):
    def __init__(self, title: str):
        super().__init__()
        self.setObjectName("Card")
        # Minor styling logic handled in QSS, but can force frame properties here
        self.setFrameShape(QFrame.Shape.StyledPanel)
        
        self.layout = QVBoxLayout()
        self.layout.setContentsMargins(15, 15, 15, 15)
        
        if title:
            lbl = QLabel(title)
            lbl.setStyleSheet("font-size: 16px; font-weight: bold;")
            self.layout.addWidget(lbl)
            
        self.setLayout(self.layout)


class MatplotlibCanvas(FigureCanvas):
    """A canvas that updates itself with Matplotlib plots."""
    
    def __init__(self, parent=None, width=5, height=4, dpi=100):
        # Allow figures to have transparent backgrounds to blend with theme
        self.fig = Figure(figsize=(width, height), dpi=dpi)
        self.fig.patch.set_alpha(0.0) 
        self.axes = self.fig.add_subplot(111)
        self.axes.patch.set_alpha(0.0)
        super().__init__(self.fig)
        self.setParent(parent)
        
        # Sizing rules
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.updateGeometry()
        
    def set_theme_colors(self, is_dark: bool):
        self.text_color = "white" if is_dark else "black"
        self.axes.tick_params(colors=self.text_color)
        self.axes.spines['bottom'].set_color(self.text_color)
        self.axes.spines['top'].set_color(self.text_color) 
        self.axes.spines['right'].set_color(self.text_color)
        self.axes.spines['left'].set_color(self.text_color)
        self.fig.canvas.draw()

    def plot_bar(self, names: list, scores: list, title="Crop Suitability"):
        self.axes.clear()
        
        # Color gradient based on score
        colors = []
        for s in scores:
            if s >= 80: colors.append("#4CAF50") # Green
            elif s >= 60: colors.append("#8BC34A") # Light Green
            elif s >= 40: colors.append("#FFC107") # Amber
            else: colors.append("#F44336") # Red
            
        bars = self.axes.bar(names, scores, color=colors)
        self.axes.set_ylim(0, 100)
        self.axes.set_ylabel("Suitability Score (%)", color=self.text_color)
        self.axes.set_title(title, color=self.text_color, fontweight='bold')
        
        # Add labels on top of bars
        for bar in bars:
            yval = bar.get_height()
            self.axes.text(bar.get_x() + bar.get_width()/2.0, yval + 2, f"{int(yval)}%", 
                           ha='center', va='bottom', color=self.text_color, fontsize=10)
                           
        self.fig.tight_layout()
        self.draw()

    def plot_gauge(self, score: int, title="Weather Risk Meter"):
        self.axes.clear()
        
        # Create a simple half-donut gauge chart
        # We need two segments: score and 100-score. Add a hidden bottom half to make it semi-circle.
        vals = [score, 100-score, 100]
        
        color = "#F44336" if score >= 70 else "#FF9800" if score >= 40 else "#4CAF50"
        colors = [color, "#e0e0e0", "white"] # White or transparent for bottom half
        
        wedges, _ = self.axes.pie(
            vals, colors=colors, startangle=180, counterclock=False, 
            radius=1.0, wedgeprops=dict(width=0.4, edgecolor='none')
        )
        # Hide the bottom half
        wedges[2].set_alpha(0.0)
        
        self.axes.text(0, -0.15, f"{score}/100", ha='center', va='center', 
                       fontsize=24, fontweight='bold', color=color)
        self.axes.set_title(title, color=self.text_color, fontweight='bold', y=0.85)

        self.fig.tight_layout()
        self.draw()
