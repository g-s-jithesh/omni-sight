import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt6.QtCore import Qt, QTimer, pyqtSignal, QObject
from PyQt6.QtGui import QFont

class OverlaySignal(QObject):
    update_text = pyqtSignal(str)

class TransparentOverlay(QWidget):
    def __init__(self):
        super().__init__()
        
        # Transparent, always on top, frameless, and click-through
        self.setWindowFlags(
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowTransparentForInput |
            Qt.WindowType.Tool  # Prevents it from showing in the taskbar
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        # Set geometry (needs application to be instanced before checking geometry in main)
        
        layout = QVBoxLayout()
        self.label = QLabel("Omni-Sight AI: Monitoring...")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setWordWrap(True)
        
        # Premium styling
        font = QFont("Segoe UI", 16, QFont.Weight.Bold)
        self.label.setFont(font)
        
        # Glassmorphism pill styling
        self.label.setStyleSheet("""
            QLabel {
                background-color: rgba(15, 23, 42, 220);
                color: #38bdf8;
                border-radius: 15px;
                padding: 20px;
                border: 2px solid rgba(255, 255, 255, 0.15);
            }
        """)
        
        layout.addWidget(self.label)
        self.setLayout(layout)
        
        self.signals = OverlaySignal()
        self.signals.update_text.connect(self._update_label_text)
        
        # Hide timer
        self.fade_timer = QTimer()
        self.fade_timer.setSingleShot(True)
        self.fade_timer.timeout.connect(self.hide_overlay)
        
    def setup_geometry(self):
        screen = QApplication.primaryScreen()
        if screen:
            screen_geometry = screen.geometry()
            width = 800
            height = 120
            x = (screen_geometry.width() - width) // 2
            y = screen_geometry.height() - height - 150
            self.setGeometry(x, y, width, height)

    def _update_label_text(self, text):
        self.label.setText(text)
        self.show()
        # Auto hide after 8 seconds of inactivity
        self.fade_timer.start(8000)
        
    def hide_overlay(self):
        self.hide()
