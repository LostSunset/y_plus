# -*- coding: utf-8 -*-
"""
Batch calculation tab for y+ calculator.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGroupBox,
    QLabel,
    QPushButton,
    QTextEdit,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
    QDoubleSpinBox,
    QRadioButton,
    QButtonGroup,
    QFileDialog,
)
from PySide6.QtCore import Signal

from src.calculator import YPlusCalculator, CalculationMethod
from src.fluids_db import get_fluid_database
from src.data_manager import ExportManager


class BatchCalculationTab(QWidget):
    """Tab for batch y+ calculation."""

    batch_completed = Signal(dict)

    def __init__(self, data_manager=None):
        """
        Initialize batch calculation tab.

        Parameters
        ----------
        data_manager : DataManager
            Data manager instance
        """
        super().__init__()
        self.data_manager = data_manager
        self.calculator = YPlusCalculator()
        self.fluid_db = get_fluid_database()
        self._init_ui()

    def _init_ui(self) -> None:
        """Initialize UI components."""
        layout = QVBoxLayout()

        # Method selection
        method_group = QGroupBox("选择计算方法")
        method_layout = QHBoxLayout()

        self.method_group = QButtonGroup()
        self.method1_radio = QRadioButton("方法 1: y+ = (y × u*) / ν")
        self.method2_radio = QRadioButton("方法 2: y+ = √(ρ × τ_w × y) / μ")

        self.method_group.addButton(self.method1_radio, 1)
        self.method_group.addButton(self.method2_radio, 2)
        self.method1_radio.setChecked(True)

        method_layout.addWidget(self.method1_radio)
        method_layout.addWidget(self.method2_radio)
        method_layout.addStretch()
        method_group.setLayout(method_layout)
        layout.addWidget(method_group)

        # Parameters group
        params_group = QGroupBox("常数参数")
        params_layout = QVBoxLayout()

        # Method 1 parameters
        self.method1_params = QWidget()
        m1_layout = QVBoxLayout()

        u_star_layout = QHBoxLayout()
        u_star_layout.addWidget(QLabel("摩擦速度 (u*) [m/s]:"))
        self.u_star_input = QDoubleSpinBox()
        self.u_star_input.setRange(0, 1e6)
        self.u_star_input.setDecimals(6)
        self.u_star_input.setValue(1.0)
        self.u_star_input.setFixedWidth(150)
        u_star_layout.addWidget(self.u_star_input)
        u_star_layout.addStretch()
        m1_layout.addLayout(u_star_layout)

        nu_layout = QHBoxLayout()
        nu_layout.addWidget(QLabel("动力黏度 (ν) [m²/s]:"))
        self.nu_input = QDoubleSpinBox()
        self.nu_input.setRange(1e-20, 1e-1)
        self.nu_input.setDecimals(10)
        self.nu_input.setValue(1.004e-6)
        self.nu_input.setFixedWidth(150)
        nu_layout.addWidget(self.nu_input)
        nu_layout.addStretch()
        m1_layout.addLayout(nu_layout)

        self.method1_params.setLayout(m1_layout)
        params_layout.addWidget(self.method1_params)

        # Method 2 parameters
        self.method2_params = QWidget()
        m2_layout = QVBoxLayout()

        rho_layout = QHBoxLayout()
        rho_layout.addWidget(QLabel("密度 (ρ) [kg/m³]:"))
        self.rho_input = QDoubleSpinBox()
        self.rho_input.setRange(0, 1e6)
        self.rho_input.setDecimals(2)
        self.rho_input.setValue(998.2)
        self.rho_input.setFixedWidth(150)
        rho_layout.addWidget(self.rho_input)
        rho_layout.addStretch()
        m2_layout.addLayout(rho_layout)

        tau_w_layout = QHBoxLayout()
        tau_w_layout.addWidget(QLabel("壁剪力 (τ_w) [Pa]:"))
        self.tau_w_input = QDoubleSpinBox()
        self.tau_w_input.setRange(0, 1e6)
        self.tau_w_input.setDecimals(6)
        self.tau_w_input.setValue(1.0)
        self.tau_w_input.setFixedWidth(150)
        tau_w_layout.addWidget(self.tau_w_input)
        tau_w_layout.addStretch()
        m2_layout.addLayout(tau_w_layout)

        mu_layout = QHBoxLayout()
        mu_layout.addWidget(QLabel("动力黏度 (μ) [Pa·s]:"))
        self.mu_input = QDoubleSpinBox()
        self.mu_input.setRange(1e-20, 10)
        self.mu_input.setDecimals(10)
        self.mu_input.setValue(1.002e-3)
        self.mu_input.setFixedWidth(150)
        mu_layout.addWidget(self.mu_input)
        mu_layout.addStretch()
        m2_layout.addLayout(mu_layout)

        self.method2_params.setLayout(m2_layout)
        self.method2_params.setVisible(False)
        params_layout.addWidget(self.method2_params)

        params_group.setLayout(params_layout)
        layout.addWidget(params_group)

        # Y values input group
        y_group = QGroupBox("壁距离值 (y) [m]")
        y_layout = QVBoxLayout()
        y_layout.addWidget(QLabel("输入多个 y 值，每行一个值 (可直接粘贴 Excel 列):"))

        self.y_values_input = QTextEdit()
        self.y_values_input.setPlaceholderText("示例:\n0.001\n0.01\n0.1\n1.0\n10.0")
        self.y_values_input.setMinimumHeight(150)
        y_layout.addWidget(self.y_values_input)

        # Button group for input
        button_layout = QHBoxLayout()
        self.load_btn = QPushButton("从文件加载")
        self.load_btn.clicked.connect(self._load_from_file)
        self.clear_input_btn = QPushButton("清除")
        self.clear_input_btn.clicked.connect(self.y_values_input.clear)
        button_layout.addWidget(self.load_btn)
        button_layout.addWidget(self.clear_input_btn)
        button_layout.addStretch()
        y_layout.addLayout(button_layout)

        y_group.setLayout(y_layout)
        layout.addWidget(y_group)

        # Calculate button
        self.batch_calculate_btn = QPushButton("批量计算")
        self.batch_calculate_btn.setFixedHeight(40)
        self.batch_calculate_btn.setStyleSheet("QPushButton { font-weight: bold; }")
        self.batch_calculate_btn.clicked.connect(self._on_batch_calculate)
        layout.addWidget(self.batch_calculate_btn)

        # Results table
        results_group = QGroupBox("批量计算结果")
        results_layout = QVBoxLayout()

        self.results_table = QTableWidget()
        self.results_table.setColumnCount(6)
        self.results_table.setHorizontalHeaderLabels(
            [
                "索引",
                "Y 值 (m)",
                "Y+ 值",
                "流动体制",
                "摩擦速度 (m/s)" if self.method1_radio.isChecked() else "壁剪力 (Pa)",
                "时间戳",
            ]
        )
        results_layout.addWidget(self.results_table)

        # Export button
        export_layout = QHBoxLayout()
        self.export_csv_btn = QPushButton("导出 CSV")
        self.export_csv_btn.clicked.connect(lambda: self._export_results("csv"))
        self.export_excel_btn = QPushButton("导出 Excel")
        self.export_excel_btn.clicked.connect(lambda: self._export_results("excel"))
        export_layout.addWidget(self.export_csv_btn)
        export_layout.addWidget(self.export_excel_btn)
        export_layout.addStretch()
        results_layout.addLayout(export_layout)

        results_group.setLayout(results_layout)
        layout.addWidget(results_group)

        layout.addStretch()
        self.setLayout(layout)

        # Connect method change
        self.method1_radio.toggled.connect(self._on_method_changed)

        # Store current results for export
        self.current_results = []

    def _on_method_changed(self) -> None:
        """Handle method selection change."""
        if self.method1_radio.isChecked():
            self.method1_params.setVisible(True)
            self.method2_params.setVisible(False)
        else:
            self.method1_params.setVisible(False)
            self.method2_params.setVisible(True)

    def _load_from_file(self) -> None:
        """Load y values from file."""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "选择文件", "", "Text Files (*.txt);;CSV Files (*.csv);;All Files (*)"
        )

        if file_path:
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                self.y_values_input.setText(content)
            except Exception as e:
                QMessageBox.critical(self, "文件读取错误", str(e))

    def _on_batch_calculate(self) -> None:
        """Handle batch calculation."""
        try:
            # Parse y values
            y_text = self.y_values_input.toPlainText().strip()
            if not y_text:
                QMessageBox.warning(self, "输入错误", "请输入至少一个 y 值")
                return

            y_values = []
            for line in y_text.split("\n"):
                line = line.strip()
                if line:
                    try:
                        y = float(line)
                        y_values.append(y)
                    except ValueError:
                        QMessageBox.warning(self, "输入错误", f"无法解析值: {line}")
                        return

            # Prepare kwargs
            if self.method1_radio.isChecked():
                method = CalculationMethod.METHOD_1
                kwargs = {
                    "u_star": self.u_star_input.value(),
                    "nu": self.nu_input.value(),
                }
            else:
                method = CalculationMethod.METHOD_2
                kwargs = {
                    "rho": self.rho_input.value(),
                    "tau_w": self.tau_w_input.value(),
                    "mu": self.mu_input.value(),
                }

            # Calculate
            batch_result = self.calculator.batch_calculate(method, y_values, **kwargs)
            self.current_results = batch_result.results

            # Display results
            self._display_batch_results(batch_result)

            # Add to history
            if self.data_manager:
                self.data_manager.history_manager.add_batch_results(batch_result)

            QMessageBox.information(
                self,
                "计算完成",
                f"成功计算 {len(batch_result.results)} 个结果\n用时: {batch_result.calculation_time:.4f} 秒",
            )

        except Exception as e:
            QMessageBox.critical(self, "计算错误", str(e))

    def _display_batch_results(self, batch_result) -> None:
        """Display batch calculation results in table."""
        self.results_table.setRowCount(0)
        self.results_table.setRowCount(len(batch_result.results))

        for row, result in enumerate(batch_result.results):
            self.results_table.setItem(row, 0, QTableWidgetItem(str(row + 1)))
            self.results_table.setItem(
                row, 1, QTableWidgetItem(f"{result.input_params['y']:.6e}")
            )
            self.results_table.setItem(row, 2, QTableWidgetItem(f"{result.y_plus:.6f}"))
            self.results_table.setItem(
                row, 3, QTableWidgetItem(result.flow_regime.value)
            )

            if "u_star" in result.input_params:
                self.results_table.setItem(
                    row, 4, QTableWidgetItem(f"{result.input_params['u_star']:.6f}")
                )
            else:
                self.results_table.setItem(
                    row, 4, QTableWidgetItem(f"{result.input_params['tau_w']:.6f}")
                )

            self.results_table.setItem(
                row, 5, QTableWidgetItem(result.timestamp.split("T")[-1][:8])
            )

    def _export_results(self, format_type: str) -> None:
        """Export results to file."""
        if not self.current_results:
            QMessageBox.warning(self, "导出错误", "没有计算结果可导出")
            return

        if format_type == "csv":
            file_path, _ = QFileDialog.getSaveFileName(
                self, "保存 CSV 文件", "", "CSV Files (*.csv)"
            )
            if file_path:
                if ExportManager.export_to_csv(self.current_results, file_path):
                    QMessageBox.information(
                        self, "导出成功", f"文件已保存: {file_path}"
                    )
                else:
                    QMessageBox.critical(self, "导出失败", "导出 CSV 失败")

        elif format_type == "excel":
            file_path, _ = QFileDialog.getSaveFileName(
                self, "保存 Excel 文件", "", "Excel Files (*.xlsx)"
            )
            if file_path:
                if ExportManager.export_to_excel(self.current_results, file_path):
                    QMessageBox.information(
                        self, "导出成功", f"文件已保存: {file_path}"
                    )
                else:
                    QMessageBox.critical(self, "导出失败", "导出 Excel 失败")
