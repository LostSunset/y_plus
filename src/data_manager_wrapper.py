# -*- coding: utf-8 -*-
"""
Data manager wrapper for the application.
"""

from src.data_manager import HistoryManager, ExportManager


class DataManager:
    """Central data manager for the application."""

    def __init__(self, max_history: int = 10):
        """
        Initialize data manager.

        Parameters
        ----------
        max_history : int
            Maximum history records (default: 10)
        """
        self.history_manager = HistoryManager(max_records=max_history)
        self.export_manager = ExportManager

    def get_history(self):
        """Get all history records."""
        return self.history_manager.get_history()

    def clear_all(self):
        """Clear all data."""
        self.history_manager.clear_history()
