"""Settings bar widget for the top of the main window."""

from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QPushButton,
    QDialog,
    QVBoxLayout,
    QLabel,
    QCheckBox,
    QSpinBox,
    QFormLayout,
    QDialogButtonBox,
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QIcon


class SettingsDialog(QDialog):
    """Dialog for editing application settings."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Settings")
        self.setMinimumWidth(400)
        
        layout = QVBoxLayout(self)
        
        # Form layout for settings
        form = QFormLayout()
        
        # Editor settings
        form.addRow(QLabel("<b>Editor</b>"))
        
        self.tab_size = QSpinBox()
        self.tab_size.setRange(1, 8)
        self.tab_size.setValue(4)
        form.addRow("Tab Size:", self.tab_size)
        
        self.auto_save = QCheckBox()
        self.auto_save.setToolTip("Automatically save files every 2 seconds")
        form.addRow("Auto Save:", self.auto_save)
        
        self.line_numbers = QCheckBox()
        self.line_numbers.setChecked(True)
        form.addRow("Show Line Numbers:", self.line_numbers)
        
        # Terminal settings
        form.addRow(QLabel(""))
        form.addRow(QLabel("<b>Terminal</b>"))
        
        self.terminal_font_size = QSpinBox()
        self.terminal_font_size.setRange(8, 24)
        self.terminal_font_size.setValue(10)
        form.addRow("Font Size:", self.terminal_font_size)
        
        layout.addLayout(form)
        
        # Buttons
        buttons = QDialogButtonBox(
            QDialogButtonBox.Ok | QDialogButtonBox.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)


class SettingsBar(QWidget):
    """Settings bar widget displayed at the top left of the window."""
    
    settings_changed = Signal(dict)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()
        self._settings = {}
    
    def _setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(5, 2, 5, 2)
        layout.setSpacing(5)
        
        # Settings button
        self.settings_btn = QPushButton("⚙ Settings")
        self.settings_btn.setMaximumWidth(100)
        self.settings_btn.clicked.connect(self._open_settings)
        layout.addWidget(self.settings_btn)
        
        layout.addStretch()
    
    def _open_settings(self):
        """Open the settings dialog."""
        dialog = SettingsDialog(self)
        
        # Load current settings
        if 'tab_size' in self._settings:
            dialog.tab_size.setValue(self._settings['tab_size'])
        if 'auto_save' in self._settings:
            dialog.auto_save.setChecked(self._settings['auto_save'])
        if 'line_numbers' in self._settings:
            dialog.line_numbers.setChecked(self._settings['line_numbers'])
        if 'terminal_font_size' in self._settings:
            dialog.terminal_font_size.setValue(self._settings['terminal_font_size'])
        
        if dialog.exec() == QDialog.Accepted:
            # Save settings
            self._settings = {
                'tab_size': dialog.tab_size.value(),
                'auto_save': dialog.auto_save.isChecked(),
                'line_numbers': dialog.line_numbers.isChecked(),
                'terminal_font_size': dialog.terminal_font_size.value(),
            }
            print(f"Settings changed: {self._settings}")  # Debug output
            self.settings_changed.emit(self._settings)
    
    def get_settings(self):
        """Get current settings."""
        return self._settings.copy()
