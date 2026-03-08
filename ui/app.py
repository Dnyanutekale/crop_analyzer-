"""
ui/app.py
Main PyQt application orchestrator (QMainWindow)
"""

import os
from PyQt6.QtWidgets import (
    QMainWindow, QTabWidget, QVBoxLayout, QWidget, 
    QMessageBox, QFileDialog
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QAction

from ui.styles import get_style
from ui.tabs.input_tab import InputTab
from ui.tabs.results_tab import ResultsTab
from ui.tabs.history_tab import HistoryTab

from logic.engine import CropEngine
from logic.risk_analyzer import RiskAnalyzer
from logic.report_generator import ReportGenerator
from utils.file_utils import save_history, get_timestamp

class CropAnalyzerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AI Smart Crop & Weather Analyzer")
        self.setMinimumSize(1000, 750)
        
        # Defaults
        self.is_dark_theme = False
        self.current_data = None
        
        # Logic instances
        self.engine = CropEngine()
        self.risk_analyzer = RiskAnalyzer()
        self.report_generator = ReportGenerator()
        
        self._init_ui()
        self.apply_theme()

    def _init_ui(self):
        # Menu Bar
        menubar = self.menuBar()
        file_menu = menubar.addMenu("File")
        
        export_action = QAction("Export Report to PDF", self)
        export_action.triggered.connect(self._export_pdf)
        file_menu.addAction(export_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        view_menu = menubar.addMenu("View")
        toggle_theme_action = QAction("Toggle Theme", self)
        toggle_theme_action.triggered.connect(self._toggle_theme)
        view_menu.addAction(toggle_theme_action)
        
        tools_menu = menubar.addMenu("Tools")
        reset_action = QAction("Reset App", self)
        reset_action.triggered.connect(self._reset_app)
        tools_menu.addAction(reset_action)
        
        # Tabs
        self.tabs = QTabWidget()
        
        self.tab_input = InputTab()
        self.tab_results = ResultsTab()
        self.tab_history = HistoryTab()
        
        self.tabs.addTab(self.tab_input, "Farm Inputs")
        self.tabs.addTab(self.tab_results, "Analysis Results")
        self.tabs.addTab(self.tab_history, "History")
        
        # Signals
        self.tab_input.analyze_requested.connect(self._process_analysis)
        
        self.setCentralWidget(self.tabs)
        
        # Status
        self.statusBar().showMessage("Ready.")
        
    def apply_theme(self):
        theme_name = "dark" if self.is_dark_theme else "light"
        self.setStyleSheet(get_style(theme_name))
        # Propagate to Canvas widgets
        self.tab_results.set_theme(self.is_dark_theme)
        
    def _toggle_theme(self):
        self.is_dark_theme = not self.is_dark_theme
        self.apply_theme()
        
    def _reset_app(self):
        rep = QMessageBox.question(
            self, "Reset Application", 
            "Are you sure you want to clear current inputs and results?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if rep == QMessageBox.StandardButton.Yes:
            self.tab_input.reset_form()
            self.tab_results.reset_view()
            self.current_data = None
            self.tabs.setCurrentIndex(0)
            self.statusBar().showMessage("App reset.")

    def _process_analysis(self, raw_data: dict):
        self.statusBar().showMessage("Analyzing inputs... Please wait.")
        self.tabs.setDisabled(True)
        
        # QTimer simulates a slight delay to allow UI to render spinner / freeze
        # and feels like a complex computation (gives "AI" feel).
        # We process immediately, but unlock UI later.
        
        try:
            # 1. Weather Logic
            risk_res = self.risk_analyzer.analyze(
                temp=raw_data["temp"], 
                rain=raw_data["rain"], 
                water_avail=raw_data["water_avail"]
            )
            
            # 2. Crop Logic
            crops_res = self.engine.recommend(
                soil=raw_data["soil"],
                season=raw_data["season"],
                rain=raw_data["rain"],
                temp=raw_data["temp"],
                water_avail=raw_data["water_avail"]
            )
            
            # Assemble payload
            full_data = {
                "timestamp": get_timestamp(),
                "location": raw_data["location"],
                "soil": raw_data["soil"],
                "season": raw_data["season"],
                "rain": raw_data["rain"],
                "temp": raw_data["temp"],
                "water_avail": raw_data["water_avail"],
                "crops": crops_res,
                "risk": risk_res
            }
            
            self.current_data = full_data
            
            # 3. Update Results Tab
            self.tab_results.display_results(full_data)
            
            # 4. Save history background
            save_history(full_data)
            self.tab_history.load_data()
            
            # Change tab
            QTimer.singleShot(800, self._analysis_done)
            
        except Exception as e:
            self.tabs.setDisabled(False)
            self.statusBar().showMessage(f"Error during analysis: {str(e)}")
            QMessageBox.critical(self, "Analysis Error", f"Failed: {e}")

    def _analysis_done(self):
        self.tabs.setDisabled(False)
        self.tabs.setCurrentWidget(self.tab_results)
        self.statusBar().showMessage("Analysis complete.", 5000)
        
    def _export_pdf(self):
        if not self.current_data:
            QMessageBox.warning(self, "Export Failed", "No logic analysis data found. Please run analysis first.")
            return
            
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Report", f"CropReport_{self.current_data['location'].replace(' ','_')}.pdf", "PDF Files (*.pdf)"
        )
        
        if file_path:
            self.statusBar().showMessage("Generating PDF... please wait.")
            success, msg = self.report_generator.export_pdf(self.current_data, file_path)
            if success:
                QMessageBox.information(self, "Export Success", msg)
                self.statusBar().showMessage("PDF Exported successfully.", 5000)
            else:
                QMessageBox.critical(self, "Export Error", msg)
                self.statusBar().showMessage("PDF Export failed.")
