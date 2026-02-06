# -*- coding: utf-8 -*-
"""
Data management module for calculation history and export.
"""

from typing import List, Dict, Any
from datetime import datetime
from collections import deque
import csv
import json

from .calculator import CalculationResult, BatchResult


class HistoryManager:
    """Manages calculation history with limited storage."""

    def __init__(self, max_records: int = 10):
        """
        Initialize history manager.

        Parameters
        ----------
        max_records : int
            Maximum number of records to keep (default: 10)
        """
        self.max_records = max_records
        self.history: deque = deque(maxlen=max_records)

    def add_result(self, result: CalculationResult) -> None:
        """Add a calculation result to history."""
        self.history.append(result)

    def add_batch_results(self, batch_result: BatchResult) -> None:
        """Add batch calculation results to history."""
        for result in batch_result.results:
            self.add_result(result)

    def get_history(self) -> List[CalculationResult]:
        """Get all history records."""
        return list(self.history)

    def get_history_dicts(self) -> List[Dict[str, Any]]:
        """Get history as list of dictionaries."""
        return [result.to_dict() for result in self.history]

    def clear_history(self) -> None:
        """Clear all history records."""
        self.history.clear()

    def delete_record(self, index: int) -> bool:
        """Delete a specific history record."""
        if 0 <= index < len(self.history):
            # Create new deque without the item at index
            new_history = deque(
                list(self.history)[:index] + list(self.history)[index + 1 :],
                maxlen=self.max_records,
            )
            self.history = new_history
            return True
        return False

    def get_count(self) -> int:
        """Get number of records in history."""
        return len(self.history)

    def is_full(self) -> bool:
        """Check if history is at max capacity."""
        return len(self.history) >= self.max_records


class ExportManager:
    """Manages export of calculation results to various formats."""

    @staticmethod
    def export_to_csv(
        results: List[CalculationResult],
        file_path: str,
        include_metadata: bool = True,
    ) -> bool:
        """
        Export calculation results to CSV file.

        Parameters
        ----------
        results : list[CalculationResult]
            List of calculation results
        file_path : str
            Output file path
        include_metadata : bool
            Include metadata (method, regime, etc.)

        Returns
        -------
        bool
            Success status
        """
        try:
            if not results:
                return False

            # Prepare data rows
            rows = []

            # Add header with export timestamp
            if include_metadata:
                rows.append(
                    [f"CFD y+ Calculator Export - {datetime.now().isoformat()}"]
                )
                rows.append([])
                rows.append(["Y+ Calculation Results"])
                rows.append([])

            # Add results header
            headers = [
                "Y+ Value",
                "Method",
                "Flow Regime",
                "Wall Distance (m)",
                "Friction Velocity (m/s)"
                if results[0].method.value == "method_1"
                else "Wall Shear Stress (Pa)",
                "Kinematic Viscosity (m²/s)"
                if results[0].method.value == "method_1"
                else "Dynamic Viscosity (Pa·s)",
                "Timestamp",
            ]
            rows.append(headers)

            # Add result rows
            for result in results:
                row = [
                    f"{result.y_plus:.6f}",
                    result.method.value,
                    result.flow_regime.value,
                ]

                # Add method-specific parameters
                params = result.input_params
                if "u_star" in params:
                    row.extend(
                        [
                            f"{params['y']:.6e}",
                            f"{params['u_star']:.6f}",
                            f"{params['nu']:.6e}",
                        ]
                    )
                else:
                    row.extend(
                        [
                            f"{params['y']:.6e}",
                            f"{params['tau_w']:.6f}",
                            f"{params['mu']:.6e}",
                        ]
                    )

                row.append(result.timestamp)
                rows.append(row)

            # Write to file
            with open(file_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerows(rows)

            return True

        except Exception as e:
            print(f"Error exporting to CSV: {e}")
            return False

    @staticmethod
    def export_to_excel(
        results: List[CalculationResult],
        file_path: str,
        include_reference: bool = True,
    ) -> bool:
        """
        Export calculation results to Excel file.

        Parameters
        ----------
        results : list[CalculationResult]
            List of calculation results
        file_path : str
            Output file path
        include_reference : bool
            Include y+ range reference sheet

        Returns
        -------
        bool
            Success status
        """
        try:
            import openpyxl
            from openpyxl.styles import Font, PatternFill, Alignment
            from openpyxl.utils import get_column_letter

            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "Results"

            # Style definitions
            header_fill = PatternFill(
                start_color="CCCCCC", end_color="CCCCCC", fill_type="solid"
            )
            header_font = Font(bold=True)

            # Add title and metadata
            ws["A1"] = "CFD y+ Calculator - Results Export"
            ws["A1"].font = Font(bold=True, size=14)

            ws["A2"] = f"Export Date: {datetime.now().isoformat()}"
            ws["A3"] = f"Total Records: {len(results)}"

            # Add headers
            row = 5
            headers = [
                "Index",
                "Y+ Value",
                "Method",
                "Flow Regime",
                "Description",
                "Wall Distance (m)",
                "Parameter 1",
                "Parameter 2",
                "Parameter 3",
                "Timestamp",
            ]

            for col, header in enumerate(headers, 1):
                cell = ws.cell(row=row, column=col)
                cell.value = header
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(horizontal="center")

            # Add result rows
            for idx, result in enumerate(results, 1):
                row += 1
                ws.cell(row=row, column=1).value = idx
                ws.cell(row=row, column=2).value = f"{result.y_plus:.6f}"
                ws.cell(row=row, column=3).value = result.method.value
                ws.cell(row=row, column=4).value = result.flow_regime.value
                ws.cell(row=row, column=5).value = result.regime_description
                ws.cell(row=row, column=6).value = result.input_params.get("y", "")

                # Add method-specific parameters
                if "u_star" in result.input_params:
                    ws.cell(
                        row=row, column=7
                    ).value = f"{result.input_params['u_star']:.6f}"
                    ws.cell(
                        row=row, column=8
                    ).value = f"{result.input_params['nu']:.6e}"
                    ws.cell(
                        row=row, column=9
                    ).value = f"{result.input_params.get('rho', '')}"
                else:
                    ws.cell(
                        row=row, column=7
                    ).value = f"{result.input_params['tau_w']:.6f}"
                    ws.cell(
                        row=row, column=8
                    ).value = f"{result.input_params['mu']:.6e}"
                    ws.cell(
                        row=row, column=9
                    ).value = f"{result.input_params.get('rho', '')}"

                ws.cell(row=row, column=10).value = result.timestamp

            # Auto-adjust column widths
            for col in range(1, len(headers) + 1):
                ws.column_dimensions[get_column_letter(col)].width = 15

            # Add reference sheet
            if include_reference:
                ref_ws = wb.create_sheet("Reference")
                ref_ws["A1"] = "Y+ Range Reference"
                ref_ws["A1"].font = Font(bold=True, size=12)

                ref_data = [
                    ["Flow Regime", "Y+ Range", "Description"],
                    ["Viscous Layer", "y+ < 1", "Viscous effects dominate"],
                    ["Buffer Layer", "1 ≤ y+ ≤ 30", "Mixed viscous-turbulent effects"],
                    ["Turbulent Layer", "y+ > 30", "Inertial forces dominate"],
                    ["", "", ""],
                    ["Recommendations:", "", ""],
                    ["Wall-resolved LES/DNS", "y+ < 0.1", "Direct simulation possible"],
                    ["Wall-modeled LES", "y+ ≈ 30-300", "Wall stress model required"],
                    ["RANS (y+ < 1)", "y+ < 1", "Wall resolving required"],
                    ["RANS (y+ ~ 30)", "y+ ≈ 1-100", "Wall function applicable"],
                ]

                for r_idx, ref_row in enumerate(ref_data, 1):
                    for c_idx, value in enumerate(ref_row, 1):
                        cell = ref_ws.cell(row=r_idx, column=c_idx)
                        cell.value = value
                        if r_idx == 1:
                            cell.font = Font(bold=True)
                        elif r_idx == 6:
                            cell.font = Font(bold=True)

                # Auto-adjust columns
                for col in range(1, 4):
                    ref_ws.column_dimensions[get_column_letter(col)].width = 25

            # Save workbook
            wb.save(file_path)
            return True

        except Exception as e:
            print(f"Error exporting to Excel: {e}")
            return False

    @staticmethod
    def export_to_json(
        results: List[CalculationResult],
        file_path: str,
    ) -> bool:
        """
        Export calculation results to JSON file.

        Parameters
        ----------
        results : list[CalculationResult]
            List of calculation results
        file_path : str
            Output file path

        Returns
        -------
        bool
            Success status
        """
        try:
            data = {
                "export_timestamp": datetime.now().isoformat(),
                "total_records": len(results),
                "results": [result.to_dict() for result in results],
            }

            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)

            return True

        except Exception as e:
            print(f"Error exporting to JSON: {e}")
            return False
