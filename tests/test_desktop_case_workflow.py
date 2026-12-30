import pytest
from PySide6.QtWidgets import QApplication, QPushButton

from agrat.application import RuntimeStatus
from agrat.desktop import MainWindow


@pytest.fixture
def qt_app() -> QApplication:
    application = QApplication.instance()
    if application is None:
        application = QApplication([])
    return application


def test_window_uses_runtime_status_and_branding(qt_app: QApplication) -> None:
    status = RuntimeStatus(version="test-version")
    window = MainWindow(status)

    assert window.windowTitle() == "AGRAT – BAT MAHLAT"
    assert window.runtime_status.version == "test-version"
    assert window.minimumWidth() >= 800
    assert not window.windowIcon().isNull()
    window.close()


def test_copy_status_action_writes_real_diagnostics(qt_app: QApplication) -> None:
    status = RuntimeStatus(
        version="test-version",
        case_storage_available=True,
    )
    window = MainWindow(status)
    window._copy_status()

    copied = qt_app.clipboard().text()
    assert "test-version" in copied
    assert "Case storage: DOSTUPNÉ" in copied
    window.close()


def test_brand_icon_is_included_as_a_package_resource() -> None:
    from importlib.resources import files

    icon = files("agrat").joinpath("resources/agrat-icon.svg")
    assert icon.is_file()
    assert "<svg" in icon.read_text(encoding="utf-8")


def test_case_workspace_exposes_detail_and_lifecycle_actions(qt_app: QApplication) -> None:
    window = MainWindow(RuntimeStatus())
    window._show_page("cases")

    buttons = {button.text() for button in window.findChildren(QPushButton)}

    assert "Detail případu" in buttons
    assert "Změnit stav" in buttons
    assert window.case_table.columnCount() == 4
    window.close()


def test_case_status_action_uses_selected_case_and_persists(qt_app, monkeypatch, tmp_path) -> None:
    from agrat.case_service import CaseService
    from agrat.domain import CaseStatus
    from agrat.storage import CaseDatabase
    import agrat.desktop as desktop

    service = CaseService(CaseDatabase(tmp_path / "desktop-test.sqlite3"))
    created = service.create(
        title="Desktop workflow test",
        purpose="Verify desktop lifecycle actions against SQLite.",
        authorization_basis="Synthetic test",
        authorization_reference="TEST-UI-001",
        authorization_scope="Synthetic metadata only.",
        authorized_by="Test owner",
        responsible_analyst="Test analyst",
    )
    monkeypatch.setattr(desktop, "get_case_service", lambda: service)
    monkeypatch.setattr(
        desktop.QInputDialog,
        "getItem",
        lambda *args, **kwargs: ("OPEN", True),
    )
    window = MainWindow(RuntimeStatus())
    window._show_page("cases")
    window.case_table.selectRow(0)

    window._change_selected_case_status()

    assert service.get(str(created.case_uuid))["status"] == CaseStatus.OPEN.value
    assert window.case_table.item(0, 2).text() == CaseStatus.OPEN.value
    window.close()
