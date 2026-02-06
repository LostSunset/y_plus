# -*- coding: utf-8 -*-
"""
Main window for CFD y+ Calculator application using PySide6.
"""

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QTabWidget,
    QStatusBar,
    QMessageBox,
)


class MainWindow(QMainWindow):
    """Main application window."""

    def __init__(self):
        """Initialize main window."""
        super().__init__()
        self.setWindowTitle("CFD y+ Calculator")
        self.setGeometry(100, 100, 1200, 700)

        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Create main layout
        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(10, 10, 10, 10)

        # Create tab widget
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)

        # Create status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready")

        # Initialize tabs (will be imported and added by main.py)
        self._tabs_dict = {}

    def add_tab(self, tab_widget: QWidget, tab_label: str) -> None:
        """
        Add a tab to the main window.

        Parameters
        ----------
        tab_widget : QWidget
            Tab widget to add
        tab_label : str
            Label for the tab
        """
        self.tabs.addTab(tab_widget, tab_label)
        self._tabs_dict[tab_label] = tab_widget

    def update_status(self, message: str) -> None:
        """Update status bar message."""
        self.status_bar.showMessage(message)

    def show_error(self, title: str, message: str) -> None:
        """Show error message dialog."""
        QMessageBox.critical(self, title, message)

    def show_warning(self, title: str, message: str) -> None:
        """Show warning message dialog."""
        QMessageBox.warning(self, title, message)

    def show_info(self, title: str, message: str) -> None:
        """Show info message dialog."""
        QMessageBox.information(self, title, message)

    def closeEvent(self, event):
        """Handle window close event."""
        reply = QMessageBox.question(
            self,
            "Exit",
            "Are you sure you want to exit?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )

        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()
