# -*- coding: utf-8 -*-
"""
Single point calculation tab for y+ calculator.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGroupBox,
    QLabel,
    QPushButton,
    QComboBox,
    QDoubleSpinBox,
    QRadioButton,
    QButtonGroup,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
)
from PySide6.QtCore import Signal

from src.calculator import YPlusCalculator, CalculationMethod
from src.fluids_db import get_fluid_database


class CalculationTab(QWidget):
    """Tab for single point y+ calculation."""

    # Signal for calculation completion
    calculation_completed = Signal(dict)

    def __init__(self, data_manager=None):
        """
        Initialize calculation tab.

        Parameters
        ----------
        data_manager : DataManager
            Data manager instance for history
        """
        super().__init__()
        self.data_manager = data_manager
        self.calculator = YPlusCalculator()
        self.fluid_db = get_fluid_database()
        self._init_ui()

    def _init_ui(self) -> None:
        """Initialize UI components."""
        layout = QVBoxLayout()

        # Method selection group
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

        # Input parameters group
        params_group = QGroupBox("输入参数")
        params_layout = QVBoxLayout()

        # Method 1 inputs
        self.method1_widget = QWidget()
        method1_layout = QVBoxLayout()

        # Wall distance
        y_layout = QHBoxLayout()
        y_layout.addWidget(QLabel("壁距离 (y) [m]:"))
        self.y_input = QDoubleSpinBox()
        self.y_input.setRange(0, 1e6)
        self.y_input.setDecimals(6)
        self.y_input.setValue(0.01)
        self.y_input.setStyleSheet("QDoubleSpinBox { width: 150px; }")
        y_layout.addWidget(self.y_input)
        y_layout.addStretch()
        method1_layout.addLayout(y_layout)

        # Friction velocity
        u_star_layout = QHBoxLayout()
        u_star_layout.addWidget(QLabel("摩擦速度 (u*) [m/s]:"))
        self.u_star_input = QDoubleSpinBox()
        self.u_star_input.setRange(0, 1e6)
        self.u_star_input.setDecimals(6)
        self.u_star_input.setValue(1.0)
        u_star_layout.addWidget(self.u_star_input)
        u_star_layout.addStretch()
        method1_layout.addLayout(u_star_layout)

        # Kinematic viscosity
        nu_layout = QHBoxLayout()
        nu_layout.addWidget(QLabel("动力黏度 (ν) [m²/s]:"))
        self.nu_input = QDoubleSpinBox()
        self.nu_input.setRange(1e-20, 1e-1)
        self.nu_input.setDecimals(10)
        self.nu_input.setValue(1.004e-6)
        nu_layout.addWidget(self.nu_input)
        nu_layout.addStretch()
        method1_layout.addLayout(nu_layout)

        self.method1_widget.setLayout(method1_layout)
        params_layout.addWidget(self.method1_widget)

        # Method 2 inputs
        self.method2_widget = QWidget()
        method2_layout = QVBoxLayout()

        # Wall distance (same for both)
        y_layout2 = QHBoxLayout()
        y_layout2.addWidget(QLabel("壁距离 (y) [m]:"))
        self.y_input2 = QDoubleSpinBox()
        self.y_input2.setRange(0, 1e6)
        self.y_input2.setDecimals(6)
        self.y_input2.setValue(0.01)
        y_layout2.addWidget(self.y_input2)
        y_layout2.addStretch()
        method2_layout.addLayout(y_layout2)

        # Density
        rho_layout = QHBoxLayout()
        rho_layout.addWidget(QLabel("密度 (ρ) [kg/m³]:"))
        self.rho_input = QDoubleSpinBox()
        self.rho_input.setRange(0, 1e6)
        self.rho_input.setDecimals(2)
        self.rho_input.setValue(998.2)
        rho_layout.addWidget(self.rho_input)
        rho_layout.addStretch()
        method2_layout.addLayout(rho_layout)

        # Wall shear stress
        tau_w_layout = QHBoxLayout()
        tau_w_layout.addWidget(QLabel("壁剪力 (τ_w) [Pa]:"))
        self.tau_w_input = QDoubleSpinBox()
        self.tau_w_input.setRange(0, 1e6)
        self.tau_w_input.setDecimals(6)
        self.tau_w_input.setValue(1.0)
        tau_w_layout.addWidget(self.tau_w_input)
        tau_w_layout.addStretch()
        method2_layout.addLayout(tau_w_layout)

        # Dynamic viscosity
        mu_layout = QHBoxLayout()
        mu_layout.addWidget(QLabel("动力黏度 (μ) [Pa·s]:"))
        self.mu_input = QDoubleSpinBox()
        self.mu_input.setRange(1e-20, 10)
        self.mu_input.setDecimals(10)
        self.mu_input.setValue(1.002e-3)
        mu_layout.addWidget(self.mu_input)
        mu_layout.addStretch()
        method2_layout.addLayout(mu_layout)

        self.method2_widget.setLayout(method2_layout)
        self.method2_widget.setVisible(False)
        params_layout.addWidget(self.method2_widget)

        params_group.setLayout(params_layout)
        layout.addWidget(params_group)

        # Fluid database group
        fluid_group = QGroupBox("流体预设值 (可选)")
        fluid_layout = QHBoxLayout()
        fluid_layout.addWidget(QLabel("选择流体:"))
        self.fluid_combo = QComboBox()
        self.fluid_combo.addItem("自定义", None)
        for name in self.fluid_db.list_fluid_names():
            self.fluid_combo.addItem(name)
        self.fluid_combo.currentIndexChanged.connect(self._on_fluid_selected)
        fluid_layout.addWidget(self.fluid_combo)
        fluid_layout.addStretch()
        fluid_group.setLayout(fluid_layout)
        layout.addWidget(fluid_group)

        # Calculate button
        self.calculate_btn = QPushButton("计算 y+")
        self.calculate_btn.setFixedHeight(40)
        self.calculate_btn.setStyleSheet("QPushButton { font-weight: bold; }")
        self.calculate_btn.clicked.connect(self._on_calculate)
        layout.addWidget(self.calculate_btn)

        # Results group
        results_group = QGroupBox("计算结果")
        results_layout = QVBoxLayout()

        self.results_table = QTableWidget()
        self.results_table.setColumnCount(4)
        self.results_table.setHorizontalHeaderLabels(["参数", "值", "单位", "说明"])
        self.results_table.setMaximumHeight(200)
        results_layout.addWidget(self.results_table)

        results_group.setLayout(results_layout)
        layout.addWidget(results_group)

        layout.addStretch()
        self.setLayout(layout)

        # Connect method radio buttons
        self.method1_radio.toggled.connect(self._on_method_changed)

    def _on_method_changed(self) -> None:
        """Handle method selection change."""
        if self.method1_radio.isChecked():
            self.method1_widget.setVisible(True)
            self.method2_widget.setVisible(False)
        else:
            self.method1_widget.setVisible(False)
            self.method2_widget.setVisible(True)

    def _on_fluid_selected(self) -> None:
        """Handle fluid selection from dropdown."""
        selected_name = self.fluid_combo.currentText()
        if selected_name == "自定义":
            return

        fluid = self.fluid_db.get_fluid_by_name(selected_name)
        if fluid:
            # Update Method 1 inputs
            self.nu_input.setValue(fluid.kinematic_viscosity)

            # Update Method 2 inputs
            self.rho_input.setValue(fluid.density)
            self.mu_input.setValue(fluid.dynamic_viscosity)

    def _on_calculate(self) -> None:
        """Handle calculate button click."""
        try:
            if self.method1_radio.isChecked():
                method = CalculationMethod.METHOD_1
                y = self.y_input.value()
                u_star = self.u_star_input.value()
                nu = self.nu_input.value()

                if nu <= 0:
                    QMessageBox.warning(self, "输入错误", "动力黏度必须大于0")
                    return

                result = self.calculator.calculate(method, y, u_star=u_star, nu=nu)
            else:
                method = CalculationMethod.METHOD_2
                y = self.y_input2.value()
                rho = self.rho_input.value()
                tau_w = self.tau_w_input.value()
                mu = self.mu_input.value()

                if mu <= 0 or rho <= 0:
                    QMessageBox.warning(self, "输入错误", "密度和动力黏度必须大于0")
                    return

                result = self.calculator.calculate(
                    method, y, rho=rho, tau_w=tau_w, mu=mu
                )

            # Display results
            self._display_result(result)

            # Add to history
            if self.data_manager:
                self.data_manager.history_manager.add_result(result)

            # Emit signal
            self.calculation_completed.emit(result.to_dict())

        except ValueError as e:
            QMessageBox.critical(self, "计算错误", str(e))
        except Exception as e:
            QMessageBox.critical(self, "错误", f"发生意外错误: {e}")

    def _display_result(self, result) -> None:
        """Display calculation result in table."""
        self.results_table.setRowCount(0)

        # Prepare result data
        results_data = [
            ("y+ 值", f"{result.y_plus:.6f}", "无量纲", "Wall normalized distance"),
            ("流动体制", result.flow_regime.value, "", ""),
            ("说明", result.regime_description[:50] + "...", "", ""),
            ("计算方法", result.method.value, "", ""),
            ("计算时间", result.timestamp, "", ""),
        ]

        # Add input parameters
        for key, value in result.input_params.items():
            if isinstance(value, float):
                results_data.append((key, f"{value:.6e}", "", ""))
            else:
                results_data.append((key, str(value), "", ""))

        # Fill table
        self.results_table.setRowCount(len(results_data))
        for row, (param, value, unit, desc) in enumerate(results_data):
            self.results_table.setItem(row, 0, QTableWidgetItem(param))
            self.results_table.setItem(row, 1, QTableWidgetItem(value))
            self.results_table.setItem(row, 2, QTableWidgetItem(unit))
            self.results_table.setItem(row, 3, QTableWidgetItem(desc))

        # Adjust row heights
        for row in range(self.results_table.rowCount()):
            self.results_table.resizeRowToContents(row)
