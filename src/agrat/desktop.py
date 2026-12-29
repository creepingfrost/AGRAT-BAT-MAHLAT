"""Windows desktop entry point for AGRAT."""

from __future__ import annotations

import sys
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QIcon
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from agrat.application import RuntimeStatus, get_runtime_status

_STYLESHEET = """
QMainWindow, QWidget#root { background: #080c12; color: #e6edf5; }
QWidget { font-family: "Segoe UI"; font-size: 10pt; }
QFrame#topbar { background: #0d141e; border-bottom: 1px solid #263342; }
QFrame#surface { background: #101923; border: 1px solid #263747; border-radius: 12px; }
QLabel#eyebrow { color: #7e9ab3; font-size: 8pt; font-weight: 700; letter-spacing: 2px; }
QLabel#brand { color: #f0f4f8; font-size: 22pt; font-weight: 700; }
QLabel#subtitle { color: #9aabba; font-size: 9pt; }
QLabel#section { color: #dce6ef; font-size: 12pt; font-weight: 650; }
QLabel#value { color: #f4f7fa; font-size: 11pt; font-weight: 600; }
QLabel#muted { color: #91a2b3; }
QLabel#status { color: #ff6a73; background: #32171d; border: 1px solid #71313a;
 border-radius: 7px; padding: 5px 10px; font-weight: 700; }
QPushButton { background: #172433; color: #e6edf5; border: 1px solid #34495c;
 border-radius: 7px; padding: 9px 14px; }
QPushButton:hover { background: #203449; border-color: #55a9d8; }
QPushButton:pressed { background: #101923; }
QLabel#footer { color: #718396; font-size: 8pt; }
"""

_RESOURCE_DIR = Path(__file__).parent / "resources"


def _capability_text(available: bool) -> str:
    return "DOSTUPNÉ" if available else "PŘIPRAVUJE SE"


def _capability_row(label: str, available: bool) -> QWidget:
    row = QWidget()
    layout = QHBoxLayout(row)
    layout.setContentsMargins(0, 7, 0, 7)
    name = QLabel(label)
    name.setObjectName("value")
    state = QLabel(_capability_text(available))
    state.setObjectName("status" if not available else "muted")
    layout.addWidget(name)
    layout.addStretch(1)
    layout.addWidget(state)
    return row


class MainWindow(QMainWindow):
    """Read-only overview of capabilities exposed by the application service."""

    def __init__(self, status: RuntimeStatus | None = None) -> None:
        super().__init__()
        self.runtime_status = status or get_runtime_status()
        self.setWindowTitle("AGRAT – BAT MAHLAT")
        self.setMinimumSize(820, 620)
        self.resize(1040, 720)

        icon_path = _RESOURCE_DIR / "agrat-icon.svg"
        if icon_path.is_file():
            self.setWindowIcon(QIcon(str(icon_path)))

        root = QWidget()
        root.setObjectName("root")
        outer = QVBoxLayout(root)
        outer.setContentsMargins(34, 28, 34, 20)
        outer.setSpacing(18)

        header = QFrame()
        header.setObjectName("topbar")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(0, 0, 0, 18)
        brand_block = QVBoxLayout()
        eyebrow = QLabel("MOBILE INTELLIGENCE  /  DIGITAL FORENSICS")
        eyebrow.setObjectName("eyebrow")
        brand = QLabel("AGRAT")
        brand.setObjectName("brand")
        subtitle = QLabel("BAT MAHLAT  ·  Lokální bezpečnostní a forenzní platforma")
        subtitle.setObjectName("subtitle")
        brand_block.addWidget(eyebrow)
        brand_block.addWidget(brand)
        brand_block.addWidget(subtitle)
        header_layout.addLayout(brand_block)
        header_layout.addStretch(1)
        version = QLabel(f"VERZE  {self.runtime_status.version}")
        version.setObjectName("muted")
        header_layout.addWidget(version, alignment=Qt.AlignmentFlag.AlignTop)
        outer.addWidget(header)

        phase_card = QFrame()
        phase_card.setObjectName("surface")
        phase_layout = QVBoxLayout(phase_card)
        phase_layout.setContentsMargins(22, 20, 22, 20)
        phase_layout.setSpacing(10)
        phase_title = QLabel("Stav platformy")
        phase_title.setObjectName("section")
        phase_layout.addWidget(phase_title)
        phase_line = QHBoxLayout()
        phase_name = QLabel(self.runtime_status.phase)
        phase_name.setObjectName("value")
        phase_line.addWidget(phase_name)
        phase_line.addStretch(1)
        phase_badge = QLabel("FOUNDATION")
        phase_badge.setObjectName("status")
        phase_line.addWidget(phase_badge)
        phase_layout.addLayout(phase_line)
        phase_description = QLabel(
            "Základ aplikačního jádra je připraven. Jednotlivé moduly budou "
            "zpřístupňovány po implementaci a ověření."
        )
        phase_description.setObjectName("muted")
        phase_description.setWordWrap(True)
        phase_layout.addWidget(phase_description)
        outer.addWidget(phase_card)

        capability_card = QFrame()
        capability_card.setObjectName("surface")
        capability_layout = QVBoxLayout(capability_card)
        capability_layout.setContentsMargins(22, 20, 22, 20)
        capability_layout.setSpacing(8)
        capability_title = QLabel("Moduly a schopnosti")
        capability_title.setObjectName("section")
        capability_layout.addWidget(capability_title)
        capability_layout.addWidget(
            _capability_row("Aplikační jádro", self.runtime_status.implementation_ready)
        )
        capability_layout.addWidget(
            _capability_row("Lokální správa případů", self.runtime_status.case_storage_available)
        )
        capability_layout.addWidget(
            _capability_row(
                "Akvizice digitálních důkazů",
                self.runtime_status.evidence_acquisition_available,
            )
        )
        outer.addWidget(capability_card)

        actions = QHBoxLayout()
        actions.addStretch(1)
        copy_button = QPushButton("Kopírovat diagnostický stav")
        copy_button.clicked.connect(self._copy_status)
        actions.addWidget(copy_button)
        outer.addLayout(actions)

        outer.addStretch(1)
        footer = QLabel(
            "AGRAT – BAT MAHLAT  ·  Lokální provoz  ·  Bez automatického odesílání dat"
        )
        footer.setObjectName("footer")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        outer.addWidget(footer)

        self.setCentralWidget(root)
        self.setStyleSheet(_STYLESHEET)

    def _copy_status(self) -> None:
        status = self.runtime_status
        lines = [
            status.application,
            f"Version: {status.version}",
            f"Phase: {status.phase}",
            f"Application core: {_capability_text(status.implementation_ready)}",
            f"Case storage: {_capability_text(status.case_storage_available)}",
            f"Evidence acquisition: {_capability_text(status.evidence_acquisition_available)}",
        ]
        QApplication.clipboard().setText("\n".join(lines))


def main() -> int:
    """Launch the AGRAT desktop application."""
    app = QApplication.instance() or QApplication(sys.argv)
    app.setApplicationName("AGRAT – BAT MAHLAT")
    app.setOrganizationName("AGRAT")
    app.setStyle("Fusion")
    app.setFont(QFont("Segoe UI", 10))
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
