"""
ui/tabs/history_tab.py
Tab 3: View past analysis runs.
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, 
    QHeaderView, QHBoxLayout, QPushButton, QMessageBox
)
from PyQt6.QtCore import Qt
from utils.file_utils import load_history
from ui.widgets import TitleLabel, SecondaryButton

class HistoryTab(QWidget):
    def __init__(self):
        super().__init__()
        self._setup_ui()
        
    def _setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        main_layout.addWidget(TitleLabel("🗂️ Analysis History"))
        
        # Tools
        btn_layout = QHBoxLayout()
        self.btn_refresh = SecondaryButton("🔄 Refresh List")
        self.btn_refresh.clicked.connect(self.load_data)
        btn_layout.addWidget(self.btn_refresh)
        btn_layout.addStretch()
        main_layout.addLayout(btn_layout)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels([
            "Timestamp", "Location", "Soil", "Top Risk", "Best Crop"
        ])
        
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.table.setWordWrap(False)
        
        main_layout.addWidget(self.table)
        self.setLayout(main_layout)
        
        self.load_data()
        
    def load_data(self):
        history = load_history()
        self.table.setRowCount(len(history))
        
        for row, rec in enumerate(history):
            ts = rec.get("timestamp", "")
            loc = rec.get("location", "")
            soil = rec.get("soil", "")
            
            risk = rec.get("risk", {}).get("risk_level", "N/A")
            
            crops = rec.get("crops", [])
            top_crop = crops[0]["crop"] if crops else "None"
            
            self.table.setItem(row, 0, QTableWidgetItem(ts))
            self.table.setItem(row, 1, QTableWidgetItem(loc))
            self.table.setItem(row, 2, QTableWidgetItem(soil))
            self.table.setItem(row, 3, QTableWidgetItem(risk))
            self.table.setItem(row, 4, QTableWidgetItem(top_crop))
