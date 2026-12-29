from pathlib import Path

import pytest
from PySide6.QtWidgets import QApplication, QTableWidget

from agrat.application import get_case_service
from agrat.case_service import CaseService
from agrat.desktop import MainWindow
from agrat.storage import CaseDatabase


@pytest.fixture
def qt_app() -> QApplication:
    application = QApplication.instance()
    if application is None:
        application = QApplication([])
    return application


def test_case_workspace_loads_real_empty_database(
    qt_app: QApplication, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    service = CaseService(CaseDatabase(tmp_path / "gui.sqlite3"))
    monkeypatch.setattr("agrat.desktop.get_case_service", lambda: service)
    window = MainWindow()

    window._show_page("cases")

    table = window.findChild(QTableWidget)
    assert table is not None
    assert table.rowCount() == 0
    assert (tmp_path / "gui.sqlite3").is_file()
    window.close()


def test_case_workspace_renders_persisted_records(
    qt_app: QApplication, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    service = CaseService(CaseDatabase(tmp_path / "gui.sqlite3"))
    service.create(
        title="GUI integration test",
        purpose="Verify records appear in the case workspace.",
        authorization_basis="Synthetic authorization",
        authorization_reference="GUI-TEST-001",
        authorization_scope="Synthetic data only.",
        authorized_by="Test owner",
        responsible_analyst="Test analyst",
    )
    monkeypatch.setattr("agrat.desktop.get_case_service", lambda: service)
    window = MainWindow()

    window._show_page("cases")

    table = window.findChild(QTableWidget)
    assert table is not None
    assert table.rowCount() == 1
    assert table.item(0, 1).text() == "GUI integration test"
    window.close()
