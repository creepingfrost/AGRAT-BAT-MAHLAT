import pytest
from PySide6.QtWidgets import QApplication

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
