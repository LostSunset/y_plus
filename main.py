# -*- coding: utf-8 -*-
"""
Main entry point for CFD y+ Calculator application.
"""

import sys
from PySide6.QtWidgets import QApplication

from ui.main_window import MainWindow
from ui.calculation_tab import CalculationTab
from ui.batch_tab import BatchCalculationTab
from ui.history_tab import HistoryTab
from ui.reference_tab import ReferenceTab
from src.data_manager_wrapper import DataManager


def main():
    """Main application entry point."""
    # Create application
    app = QApplication(sys.argv)

    # Set application properties
    app.setApplicationName("CFD y+ Calculator")
    app.setApplicationVersion("1.0.0")
    app.setStyle("Fusion")

    # Create data manager
    data_manager = DataManager(max_history=10)

    # Create main window
    main_window = MainWindow()

    # Create tabs
    calculation_tab = CalculationTab(data_manager=data_manager)
    batch_tab = BatchCalculationTab(data_manager=data_manager)
    history_tab = HistoryTab(data_manager=data_manager)
    reference_tab = ReferenceTab()

    # Add tabs to main window
    main_window.add_tab(calculation_tab, "单点计算")
    main_window.add_tab(batch_tab, "批量计算")
    main_window.add_tab(history_tab, "历史记录")
    main_window.add_tab(reference_tab, "参考图表")

    # Connect signals
    calculation_tab.calculation_completed.connect(
        lambda result: history_tab.refresh_history()
    )
    batch_tab.batch_completed.connect(lambda result: history_tab.refresh_history())

    # Show window
    main_window.show()

    # Run application
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
