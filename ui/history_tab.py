# -*- coding: utf-8 -*-
"""
History tab for y+ calculator.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QPushButton,
    QMessageBox,
)
from src.data_manager import ExportManager


class HistoryTab(QWidget):
    """Tab for viewing and managing calculation history."""

    def __init__(self, data_manager=None):
        """
        Initialize history tab.

        Parameters
        ----------
        data_manager : DataManager
            Data manager instance
        """
        super().__init__()
        self.data_manager = data_manager
        self._init_ui()

    def _init_ui(self) -> None:
        """Initialize UI components."""
        layout = QVBoxLayout()

        # History table
        self.history_table = QTableWidget()
        self.history_table.setColumnCount(7)
        self.history_table.setHorizontalHeaderLabels(
            ["索引", "Y+ 值", "Y 值 (m)", "计算方法", "流动体制", "时间戳", "详情"]
        )
        self.history_table.setSelectionBehavior(QTableWidget.SelectRows)
        layout.addWidget(self.history_table)

        # Button group
        button_layout = QHBoxLayout()

        self.export_csv_btn = QPushButton("导出为 CSV")
        self.export_csv_btn.clicked.connect(self._export_csv)
        button_layout.addWidget(self.export_csv_btn)

        self.export_excel_btn = QPushButton("导出为 Excel")
        self.export_excel_btn.clicked.connect(self._export_excel)
        button_layout.addWidget(self.export_excel_btn)

        self.delete_btn = QPushButton("删除选中记录")
        self.delete_btn.clicked.connect(self._delete_record)
        button_layout.addWidget(self.delete_btn)

        self.clear_btn = QPushButton("清除所有记录")
        self.clear_btn.clicked.connect(self._clear_all)
        button_layout.addWidget(self.clear_btn)

        self.refresh_btn = QPushButton("刷新")
        self.refresh_btn.clicked.connect(self.refresh_history)
        button_layout.addWidget(self.refresh_btn)

        button_layout.addStretch()
        layout.addLayout(button_layout)

        self.setLayout(layout)

    def refresh_history(self) -> None:
        """Refresh history table from data manager."""
        if not self.data_manager:
            return

        history = self.data_manager.history_manager.get_history()
        self.history_table.setRowCount(0)
        self.history_table.setRowCount(len(history))

        for row, result in enumerate(history):
            # Index
            self.history_table.setItem(row, 0, QTableWidgetItem(str(row + 1)))

            # Y+ value
            self.history_table.setItem(row, 1, QTableWidgetItem(f"{result.y_plus:.6f}"))

            # Y value
            y_val = result.input_params.get("y", "")
            self.history_table.setItem(row, 2, QTableWidgetItem(f"{y_val:.6e}"))

            # Method
            self.history_table.setItem(row, 3, QTableWidgetItem(result.method.value))

            # Flow regime
            self.history_table.setItem(
                row, 4, QTableWidgetItem(result.flow_regime.value)
            )

            # Timestamp
            timestamp = result.timestamp.split("T")[-1][:8]
            self.history_table.setItem(row, 5, QTableWidgetItem(timestamp))

            # Details - truncated regime description
            desc = (
                result.regime_description[:50] + "..."
                if len(result.regime_description) > 50
                else result.regime_description
            )
            self.history_table.setItem(row, 6, QTableWidgetItem(desc))

    def _export_csv(self) -> None:
        """Export history to CSV."""
        if not self.data_manager:
            QMessageBox.warning(self, "导出错误", "数据管理器未初始化")
            return

        history = self.data_manager.history_manager.get_history()
        if not history:
            QMessageBox.warning(self, "导出错误", "历史记录为空")
            return

        from PySide6.QtWidgets import QFileDialog

        file_path, _ = QFileDialog.getSaveFileName(
            self, "保存 CSV 文件", "", "CSV Files (*.csv)"
        )

        if file_path:
            if ExportManager.export_to_csv(history, file_path):
                QMessageBox.information(self, "导出成功", f"文件已保存: {file_path}")
            else:
                QMessageBox.critical(self, "导出失败", "导出 CSV 失败")

    def _export_excel(self) -> None:
        """Export history to Excel."""
        if not self.data_manager:
            QMessageBox.warning(self, "导出错误", "数据管理器未初始化")
            return

        history = self.data_manager.history_manager.get_history()
        if not history:
            QMessageBox.warning(self, "导出错误", "历史记录为空")
            return

        from PySide6.QtWidgets import QFileDialog

        file_path, _ = QFileDialog.getSaveFileName(
            self, "保存 Excel 文件", "", "Excel Files (*.xlsx)"
        )

        if file_path:
            if ExportManager.export_to_excel(history, file_path):
                QMessageBox.information(self, "导出成功", f"文件已保存: {file_path}")
            else:
                QMessageBox.critical(self, "导出失败", "导出 Excel 失败")

    def _delete_record(self) -> None:
        """Delete selected history record."""
        if not self.data_manager:
            return

        selected_rows = self.history_table.selectionModel().selectedRows()
        if not selected_rows:
            QMessageBox.warning(self, "删除错误", "请选择要删除的记录")
            return

        # Delete from highest index to lowest to avoid index shifting
        for model_index in sorted(selected_rows, reverse=True):
            row = model_index.row()
            self.data_manager.history_manager.delete_record(row)

        self.refresh_history()
        QMessageBox.information(self, "删除成功", f"已删除 {len(selected_rows)} 条记录")

    def _clear_all(self) -> None:
        """Clear all history records."""
        if not self.data_manager:
            return

        reply = QMessageBox.question(
            self,
            "确认清除",
            "确定要清除所有历史记录吗?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )

        if reply == QMessageBox.Yes:
            self.data_manager.history_manager.clear_history()
            self.refresh_history()
            QMessageBox.information(self, "清除成功", "所有历史记录已清除")
