# -*- coding: utf-8 -*-
"""
Reference chart tab for y+ calculator.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QGroupBox,
    QLabel,
)
from PySide6.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

from src.constants import YPlusRange


class ReferenceTab(QWidget):
    """Tab for displaying y+ range reference and recommendations."""

    def __init__(self):
        """Initialize reference tab."""
        super().__init__()
        self._init_ui()

    def _init_ui(self) -> None:
        """Initialize UI components."""
        layout = QVBoxLayout()

        # Create matplotlib figure
        self.figure = Figure(figsize=(10, 8), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)

        # Draw reference charts
        self._draw_reference_chart()

        # Add information panel
        info_group = QGroupBox("Y+ 范围参考说明")
        info_layout = QVBoxLayout()

        info_text = """
        <b>Y+ 值范围分类：</b><br>
        <b>黏性层 (Viscous Layer):</b> y+ < 1.0<br>
        &nbsp;&nbsp;• 黏性效应占主导<br>
        &nbsp;&nbsp;• 需要精细网格<br>
        &nbsp;&nbsp;• 适用于 wall-resolved LES/DNS<br>
        <br>
        <b>缓冲层 (Buffer Layer):</b> 1.0 ≤ y+ ≤ 30<br>
        &nbsp;&nbsp;• 黏性和湍流混合效应<br>
        &nbsp;&nbsp;• 过渡区域<br>
        &nbsp;&nbsp;• 需要特殊处理<br>
        <br>
        <b>湍流层 (Turbulent Layer):</b> y+ > 30<br>
        &nbsp;&nbsp;• 惯性力占主导<br>
        &nbsp;&nbsp;• 可使用壁函数<br>
        &nbsp;&nbsp;• 网格可相对粗糙<br>
        <br>
        <b>应用建议：</b><br>
        • <b>RANS (wall-resolving):</b> y+ < 1<br>
        • <b>RANS with wall functions:</b> 30 < y+ < 300<br>
        • <b>Wall-modeled LES:</b> 30 < y+ < 300<br>
        • <b>Wall-resolved LES:</b> y+ < 1<br>
        • <b>Wall-resolved DNS:</b> y+ < 1, Δx+ < 5, Δz+ < 3
        """

        info_label = QLabel(info_text)
        info_label.setTextFormat(Qt.RichText)
        info_label.setWordWrap(True)
        info_layout.addWidget(info_label)

        info_group.setLayout(info_layout)
        layout.addWidget(info_group)

        self.setLayout(layout)

    def _draw_reference_chart(self) -> None:
        """Draw y+ reference chart."""
        ax = self.figure.add_subplot(111)

        # Define regions
        viscous_max = YPlusRange.VISCOUS_MAX
        buffer_max = YPlusRange.BUFFER_MAX

        # Create horizontal bands
        ax.axvspan(
            1e-3, viscous_max, alpha=0.3, color="blue", label="Viscous Layer (y+ < 1)"
        )
        ax.axvspan(
            viscous_max,
            buffer_max,
            alpha=0.3,
            color="green",
            label="Buffer Layer (1 ≤ y+ ≤ 30)",
        )
        ax.axvspan(
            buffer_max,
            1e4,
            alpha=0.3,
            color="orange",
            label="Turbulent Layer (y+ > 30)",
        )

        # Add vertical lines at key thresholds
        ax.axvline(viscous_max, color="blue", linestyle="--", linewidth=2)
        ax.axvline(buffer_max, color="green", linestyle="--", linewidth=2)

        # Add annotations
        ax.text(
            0.005,
            0.95,
            "Viscous",
            transform=ax.transAxes,
            fontsize=12,
            fontweight="bold",
            color="blue",
        )
        ax.text(
            0.3,
            0.95,
            "Buffer",
            transform=ax.transAxes,
            fontsize=12,
            fontweight="bold",
            color="green",
        )
        ax.text(
            0.7,
            0.95,
            "Turbulent",
            transform=ax.transAxes,
            fontsize=12,
            fontweight="bold",
            color="orange",
        )

        # Add recommendation zones
        ax.axvline(
            0.1,
            color="red",
            linestyle=":",
            linewidth=2,
            label="DNS/wall-resolved LES threshold",
        )
        ax.text(
            0.1,
            0.85,
            "y+ = 0.1\n(DNS)",
            transform=ax.transAxes,
            fontsize=10,
            color="red",
        )

        # Add RANS wall function zone
        ax.axvspan(30, 300, alpha=0.1, color="purple", linestyle="--")
        ax.text(
            0.5,
            0.75,
            "RANS wall function\nzone (y+ ≈ 30-300)",
            transform=ax.transAxes,
            fontsize=10,
            style="italic",
            bbox=dict(boxstyle="round", facecolor="wheat", alpha=0.5),
        )

        # Configure axis
        ax.set_xscale("log")
        ax.set_xlim(1e-3, 1e4)
        ax.set_ylim(0, 1)
        ax.set_xlabel(
            "y+ (dimensionless wall distance)", fontsize=12, fontweight="bold"
        )
        ax.set_title(
            "Y+ Range Classification and Recommendation", fontsize=14, fontweight="bold"
        )
        ax.legend(loc="lower right", fontsize=10)

        # Remove y-axis ticks
        ax.set_yticks([])

        # Add grid
        ax.grid(True, which="both", alpha=0.3, linestyle="-", linewidth=0.5)
        ax.grid(True, which="minor", alpha=0.1, linestyle="--", linewidth=0.3)

        # Adjust layout to prevent title cutoff
        self.figure.tight_layout(pad=2.0, rect=[0, 0, 1, 0.96])
