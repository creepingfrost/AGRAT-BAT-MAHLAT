"""Windows desktop shell for AGRAT – BAT MAHLAT."""

from __future__ import annotations

import sys
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QIcon
from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QFrame,
    QHBoxLayout,
    QLabel,
    QInputDialog,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from agrat.application import (
    RuntimeStatus,
    get_case_service,
    get_runtime_status,
)
from agrat.product_catalog import MODULE_BY_KEY

_STYLESHEET = """
QMainWindow, QWidget#root { background: #080d13; color: #e6edf5; }
QWidget { font-family: "Segoe UI"; font-size: 10pt; }
QFrame#sidebar { background: #0b121a; border-right: 1px solid #263442; }
QFrame#topbar { background: #0d151f; border-bottom: 1px solid #263442; }
QFrame#content { background: #0d151f; border: 1px solid #263442; border-radius: 12px; }
QLabel#eyebrow { color: #7e9ab3; font-size: 8pt; font-weight: 700; letter-spacing: 1px; }
QLabel#brand { color: #f0f4f8; font-size: 19pt; font-weight: 750; }
QLabel#subtitle { color: #91a4b7; font-size: 9pt; }
QLabel#pageTitle { color: #f1f5f9; font-size: 21pt; font-weight: 700; }
QLabel#sectionTitle { color: #dce6ef; font-size: 11pt; font-weight: 700; }
QLabel#body { color: #b7c5d2; }
QLabel#muted { color: #8295a8; }
QLabel#status { color: #f3c779; background: #302719; border: 1px solid #6e542b;
 border-radius: 6px; padding: 4px 8px; font-size: 8pt; font-weight: 700; }
QLabel#statusReady { color: #8ed5b0; background: #142a22; border: 1px solid #285a45;
 border-radius: 6px; padding: 4px 8px; font-size: 8pt; font-weight: 700; }
QPushButton#navButton { text-align: left; color: #aebdca; background: transparent;
 border: 1px solid transparent; border-radius: 7px; padding: 9px 11px; }
QPushButton#navButton:hover { color: #f1f5f9; background: #142130; }
QPushButton#navButton:checked { color: #f4f8fc; background: #182b3c;
 border: 1px solid #31516b; }
QPushButton#utilityButton { color: #dce6ef; background: #172433; border: 1px solid #34495c;
 border-radius: 7px; padding: 9px 13px; }
QPushButton#utilityButton:hover { background: #203449; border-color: #55a9d8; }
QFrame#notice { background: #171d25; border: 1px solid #394654; border-radius: 9px; }
QFrame#metric { background: #111d28; border: 1px solid #293d4e; border-radius: 9px; }
QLabel#metricValue { color: #f4f7fa; font-size: 17pt; font-weight: 700; }
QLabel#metricLabel { color: #8fa3b6; font-size: 8pt; }
QLabel#footer { color: #718396; font-size: 8pt; }
QScrollArea { border: none; background: transparent; }
"""

_RESOURCE_DIR = Path(__file__).parent / "resources"


def _capability_text(available: bool) -> str:
    return "DOSTUPNÉ" if available else "PŘIPRAVUJE SE"


def _label(text: str, object_name: str) -> QLabel:
    label = QLabel(text)
    label.setObjectName(object_name)
    label.setWordWrap(True)
    return label


class MainWindow(QMainWindow):
    """Navigation shell; unfinished product capabilities are never simulated."""

    def __init__(self, status: RuntimeStatus | None = None) -> None:
        super().__init__()
        self.runtime_status = status or get_runtime_status()
        self._navigation: dict[str, QPushButton] = {}
        self._current_page = "overview"
        self.setWindowTitle("AGRAT – BAT MAHLAT")
        self.setMinimumSize(980, 680)
        self.resize(1240, 820)

        icon_path = _RESOURCE_DIR / "agrat-icon.svg"
        if icon_path.is_file():
            self.setWindowIcon(QIcon(str(icon_path)))

        root = QWidget()
        root.setObjectName("root")
        root_layout = QHBoxLayout(root)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)
        root_layout.addWidget(self._build_sidebar())

        workspace = QWidget()
        workspace_layout = QVBoxLayout(workspace)
        workspace_layout.setContentsMargins(24, 18, 24, 18)
        workspace_layout.setSpacing(18)
        workspace_layout.addWidget(self._build_topbar())

        self.page_host = QWidget()
        self.page_host.setObjectName("pageHost")
        self.page_layout = QVBoxLayout(self.page_host)
        self.page_layout.setContentsMargins(0, 0, 0, 0)
        self.page_layout.setSpacing(0)
        workspace_layout.addWidget(self.page_host, 1)

        footer = _label(
            "AGRAT – BAT MAHLAT  ·  Lokální provoz  ·  Bez automatického odesílání dat",
            "footer",
        )
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        workspace_layout.addWidget(footer)
        root_layout.addWidget(workspace, 1)

        self.setCentralWidget(root)
        self.setStyleSheet(_STYLESHEET)
        self._show_page("overview")

    def _build_sidebar(self) -> QWidget:
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(252)
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(16, 22, 16, 16)
        layout.setSpacing(8)

        layout.addWidget(_label("LOCAL FORENSICS PLATFORM", "eyebrow"))
        layout.addWidget(_label("AGRAT", "brand"))
        layout.addWidget(_label("BAT MAHLAT  ·  0.2 TEST BETA", "subtitle"))
        layout.addSpacing(18)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        nav_content = QWidget()
        nav_layout = QVBoxLayout(nav_content)
        nav_layout.setContentsMargins(0, 0, 0, 0)
        nav_layout.setSpacing(4)

        groups = (
            ("WORKSPACE", ("overview", "cases")),
            ("DEVICE", ("device", "acquisition")),
            (
                "INTELLIGENCE",
                ("bluetooth", "location", "telecom", "artifacts", "vulnerability", "spyware"),
            ),
            ("ANALYSIS", ("correlation", "timeline")),
            ("EVIDENCE & OUTPUT", ("evidence", "reporting")),
            ("GOVERNANCE", ("policy", "laboratory")),
        )
        for heading, keys in groups:
            nav_layout.addWidget(_label(heading, "eyebrow"))
            for key in keys:
                module = MODULE_BY_KEY[key]
                button = QPushButton(module.title)
                button.setObjectName("navButton")
                button.setCheckable(True)
                button.setAutoExclusive(False)
                button.clicked.connect(lambda checked=False, page=key: self._show_page(page))
                self._navigation[key] = button
                nav_layout.addWidget(button)
            nav_layout.addSpacing(9)

        nav_layout.addStretch(1)
        scroll.setWidget(nav_content)
        layout.addWidget(scroll, 1)
        layout.addWidget(_label("TEST BETA  ·  SYNTHETIC DATA ONLY", "footer"))
        return sidebar

    def _build_topbar(self) -> QWidget:
        bar = QFrame()
        bar.setObjectName("topbar")
        layout = QHBoxLayout(bar)
        layout.setContentsMargins(0, 0, 0, 14)
        title = _label("AGRAT / BAT MAHLAT", "eyebrow")
        layout.addWidget(title)
        layout.addStretch(1)
        phase = QLabel(self.runtime_status.phase)
        phase.setObjectName("statusReady")
        layout.addWidget(phase)
        version = _label(f"v{self.runtime_status.version}", "muted")
        layout.addWidget(version)
        copy_button = QPushButton("Kopírovat diagnostiku")
        copy_button.setObjectName("utilityButton")
        copy_button.clicked.connect(self._copy_status)
        layout.addWidget(copy_button)
        return bar

    def _clear_page(self) -> None:
        while self.page_layout.count():
            item = self.page_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

    def _show_page(self, key: str) -> None:
        module = MODULE_BY_KEY[key]
        self._current_page = key
        self.current_page_title = module.title
        for nav_key, button in self._navigation.items():
            button.setChecked(nav_key == key)

        self._clear_page()
        page = QWidget()
        page_layout = QVBoxLayout(page)
        page_layout.setContentsMargins(0, 4, 0, 0)
        page_layout.setSpacing(18)

        header = QHBoxLayout()
        heading_block = QVBoxLayout()
        eyebrow_text = "PRODUCT MODULE" if key != "overview" else "SYSTEM OVERVIEW"
        heading_block.addWidget(_label(eyebrow_text, "eyebrow"))
        heading_block.addWidget(_label(module.title, "pageTitle"))
        header.addLayout(heading_block, 1)
        state = QLabel("FOUNDATION" if key == "overview" else module.status)
        state.setObjectName("statusReady" if key == "overview" else "status")
        header.addWidget(state, alignment=Qt.AlignmentFlag.AlignTop)
        page_layout.addLayout(header)
        page_layout.addWidget(_label(module.description, "body"))

        if key == "overview":
            page_layout.addWidget(self._build_overview())
        elif key == "cases":
            page_layout.addWidget(self._build_cases())
        else:
            page_layout.addWidget(self._build_module_notice(module.title))
        page_layout.addStretch(1)
        self.page_layout.addWidget(page)

    def _build_overview(self) -> QWidget:
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(16)

        metrics = QHBoxLayout()
        metrics.setSpacing(12)
        cases = get_case_service().list_cases()
        active_cases = sum(record["status"] in {"OPEN", "SUSPENDED"} for record in cases)
        for value, label in (
            ("14", "FUNKČNÍ OBLASTI"),
            ("0", "IMPLEMENTOVANÉ ANALYTICKÉ MODULY"),
            (str(active_cases), "AKTIVNÍ PŘÍPADY"),
        ):
            metric = QFrame()
            metric.setObjectName("metric")
            metric_layout = QVBoxLayout(metric)
            metric_layout.setContentsMargins(16, 14, 16, 14)
            metric_layout.addWidget(_label(value, "metricValue"))
            metric_layout.addWidget(_label(label, "metricLabel"))
            metrics.addWidget(metric)
        layout.addLayout(metrics)

        capabilities = QFrame()
        capabilities.setObjectName("content")
        cap_layout = QVBoxLayout(capabilities)
        cap_layout.setContentsMargins(20, 18, 20, 18)
        cap_layout.setSpacing(10)
        cap_layout.addWidget(_label("ZÁKLADNÍ SCHOPNOSTI", "sectionTitle"))
        for name, available in (
            ("Aplikační jádro", self.runtime_status.implementation_ready),
            ("Lokální správa případů", self.runtime_status.case_storage_available),
            ("Akvizice digitálních důkazů", self.runtime_status.evidence_acquisition_available),
        ):
            row = QHBoxLayout()
            row.addWidget(_label(name, "body"))
            row.addStretch(1)
            state_name = "statusReady" if available else "status"
            row.addWidget(_label(_capability_text(available), state_name))
            cap_layout.addLayout(row)
        layout.addWidget(capabilities)

        layout.addWidget(self._build_module_notice("AGRAT"))
        return container

    def _build_cases(self) -> QWidget:
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        toolbar = QHBoxLayout()
        toolbar.addWidget(_label("LOKÁLNÍ TESTOVACÍ PŘÍPADY", "sectionTitle"))
        toolbar.addStretch(1)
        create_button = QPushButton("Nový případ")
        create_button.setObjectName("utilityButton")
        create_button.clicked.connect(self._create_case)
        refresh_button = QPushButton("Obnovit")
        refresh_button.setObjectName("utilityButton")
        refresh_button.clicked.connect(self._refresh_cases)
        toolbar.addWidget(refresh_button)
        toolbar.addWidget(create_button)
        layout.addWidget(
            _label(
                "TESTOVACÍ BETA: ukládají se pouze metadata. Databáze není šifrovaná. "
                "Nepoužívej skutečné osobní údaje ani ostré důkazní materiály.",
                "muted",
            )
        )
        layout.addLayout(toolbar)

        self.case_table = QTableWidget(0, 4)
        self.case_table.setHorizontalHeaderLabels(["UUID", "Název", "Stav", "Vytvořeno (UTC)"])
        self.case_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.case_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.case_table.setAlternatingRowColors(True)
        self.case_table.setColumnWidth(0, 270)
        self.case_table.setColumnWidth(1, 220)
        self.case_table.setColumnWidth(2, 100)
        self.case_table.horizontalHeader().setStretchLastSection(True)
        self.case_table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.case_table.itemDoubleClicked.connect(lambda _item: self._show_selected_case())
        actions = QHBoxLayout()
        details_button = QPushButton("Detail případu")
        details_button.setObjectName("utilityButton")
        details_button.clicked.connect(self._show_selected_case)
        transition_button = QPushButton("Změnit stav")
        transition_button.setObjectName("utilityButton")
        transition_button.clicked.connect(self._change_selected_case_status)
        actions.addStretch(1)
        actions.addWidget(details_button)
        actions.addWidget(transition_button)
        layout.addWidget(self.case_table, 1)
        layout.addLayout(actions)
        self._refresh_cases()
        return container

    def _refresh_cases(self) -> None:
        """Reload persisted case metadata into the desktop table."""
        if not hasattr(self, "case_table"):
            return
        records = get_case_service().list_cases()
        self.case_table.setRowCount(len(records))
        for row_index, record in enumerate(records):
            values = (
                record["case_uuid"],
                record["title"],
                record["status"],
                record["created_at"],
            )
            for column, value in enumerate(values):
                self.case_table.setItem(row_index, column, QTableWidgetItem(value))

    def _refresh_cases(self) -> None:
        """Reload persisted case metadata into the desktop table."""
        if not hasattr(self, "case_table"):
            return
        records = get_case_service().list_cases()
        self.case_table.setRowCount(len(records))
        for row_index, record in enumerate(records):
            values = (
                record["case_uuid"],
                record["title"],
                record["status"],
                record["created_at"],
            )
            for column, value in enumerate(values):
                self.case_table.setItem(row_index, column, QTableWidgetItem(value))

    def _selected_case_uuid(self) -> str | None:
        row = self.case_table.currentRow()
        if row < 0:
            return None
        item = self.case_table.item(row, 0)
        return item.text() if item is not None else None

    def _show_selected_case(self) -> None:
        case_uuid = self._selected_case_uuid()
        if case_uuid is None:
            QMessageBox.information(self, "Vyber případ", "Nejprve vyber případ ze seznamu.")
            return
        try:
            record = get_case_service().get(case_uuid)
        except (ValueError, LookupError, RuntimeError) as error:
            QMessageBox.warning(self, "Detail případu není dostupný", str(error))
            self._refresh_cases()
            return

        dialog = QDialog(self)
        dialog.setWindowTitle("Detail testovacího případu")
        dialog.setMinimumWidth(560)
        form = QFormLayout(dialog)
        labels = (
            ("case_uuid", "UUID"),
            ("title", "Název"),
            ("purpose", "Účel"),
            ("status", "Stav"),
            ("authorization_basis", "Titul oprávnění"),
            ("authorization_reference", "Reference oprávnění"),
            ("authorization_scope", "Rozsah oprávnění"),
            ("authorized_by", "Oprávnění deklaroval"),
            ("authorization_verified_at", "Ověřeno (UTC)"),
            ("responsible_analyst", "Odpovědný analytik"),
            ("created_at", "Vytvořeno (UTC)"),
            ("updated_at", "Aktualizováno (UTC)"),
        )
        for key, label in labels:
            value = QLabel(record.get(key, ""))
            value.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
            value.setWordWrap(True)
            form.addRow(label, value)
        close_button = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
        close_button.rejected.connect(dialog.reject)
        form.addRow(close_button)
        dialog.exec()

    def _change_selected_case_status(self) -> None:
        case_uuid = self._selected_case_uuid()
        if case_uuid is None:
            QMessageBox.information(self, "Vyber případ", "Nejprve vyber případ ze seznamu.")
            return
        try:
            record = get_case_service().get(case_uuid)
        except (ValueError, LookupError, RuntimeError) as error:
            QMessageBox.warning(self, "Případ není dostupný", str(error))
            self._refresh_cases()
            return

        current = record["status"]
        transitions = {
            "DRAFT": ("OPEN", "CLOSED"),
            "OPEN": ("SUSPENDED", "CLOSED"),
            "SUSPENDED": ("OPEN", "CLOSED"),
            "CLOSED": (),
        }
        allowed = transitions.get(current, ())
        if not allowed:
            QMessageBox.information(
                self,
                "Případ je uzavřen",
                "Uzavřený případ již nelze znovu otevřít.",
            )
            return

        from agrat.domain import CaseStatus

        selected, accepted = QInputDialog.getItem(
            self,
            "Změna stavu případu",
            f"Aktuální stav: {current}. Vyber povolený následující stav:",
            list(allowed),
            0,
            False,
        )
        if not accepted:
            return
        try:
            get_case_service().set_status(case_uuid, CaseStatus(selected))
        except (ValueError, LookupError, RuntimeError) as error:
            QMessageBox.warning(self, "Stav nebyl změněn", str(error))
            self._refresh_cases()
            return
        self._refresh_cases()

    def _create_case(self) -> None:
        dialog = QDialog(self)
        dialog.setWindowTitle("Nový testovací případ")
        form = QFormLayout(dialog)
        fields: dict[str, QLineEdit] = {}
        definitions = (
            ("title", "Název", "Testovací případ"),
            ("purpose", "Účel", "Ověření lokální správy metadat"),
            ("authorization_basis", "Titul oprávnění", "Vlastní testovací data"),
            ("authorization_reference", "Reference", "TEST-AUTH-001"),
            ("authorization_scope", "Rozsah", "Pouze syntetická testovací metadata"),
            ("authorized_by", "Oprávnění deklaroval", "Vlastník testu"),
            ("responsible_analyst", "Odpovědný analytik", "Testovací analytik"),
        )
        for key, label, placeholder in definitions:
            field = QLineEdit()
            field.setPlaceholderText(placeholder)
            fields[key] = field
            form.addRow(label, field)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        form.addRow(buttons)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        values = {key: field.text().strip() for key, field in fields.items()}
        if any(not value for value in values.values()):
            QMessageBox.warning(
                self,
                "Neúplný formulář",
                "Vyplň všechna pole. Případ nebyl vytvořen.",
            )
            return
        try:
            record = get_case_service().create(
                title=values["title"],
                purpose=values["purpose"],
                authorization_basis=values["authorization_basis"],
                authorization_reference=values["authorization_reference"],
                authorization_scope=values["authorization_scope"],
                authorized_by=values["authorized_by"],
                responsible_analyst=values["responsible_analyst"],
            )
        except (ValueError, RuntimeError) as error:
            QMessageBox.warning(self, "Případ nelze vytvořit", str(error))
            return
        self._refresh_cases()
        QMessageBox.information(
            self,
            "Případ vytvořen",
            f"UUID: {record.case_uuid}",
        )

    def _build_module_notice(self, title: str) -> QWidget:
        notice = QFrame()
        notice.setObjectName("notice")
        layout = QVBoxLayout(notice)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(9)
        layout.addWidget(_label("TATO OBLAST ZATÍM NENÍ IMPLEMENTOVÁNA", "sectionTitle"))
        layout.addWidget(
            _label(
                f"Oblast „{title}“ je součástí produktové struktury AGRAT, ale v této verzi "
                "neprovádí žádné operace a nezobrazuje žádná simulovaná data.",
                "body",
            )
        )
        layout.addWidget(
            _label(
                "Stav: PLANNED · Žádná akvizice, analýza ani zápis do případů zde nejsou aktivní.",
                "muted",
            )
        )
        return notice

    def _copy_status(self) -> None:
        status = self.runtime_status
        lines = [
            status.application,
            f"Version: {status.version}",
            f"Phase: {status.phase}",
            f"Application core: {_capability_text(status.implementation_ready)}",
            f"Case storage: {_capability_text(status.case_storage_available)}",
            f"Evidence acquisition: {_capability_text(status.evidence_acquisition_available)}",
            f"Current page: {self._current_page}",
        ]
        QApplication.clipboard().setText("\n".join(lines))


def main() -> int:
    """Launch the AGRAT desktop application."""
    app = QApplication(sys.argv)
    app.setApplicationName("AGRAT – BAT MAHLAT")
    app.setOrganizationName("AGRAT")
    app.setStyle("Fusion")
    app.setFont(QFont("Segoe UI", 10))
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
