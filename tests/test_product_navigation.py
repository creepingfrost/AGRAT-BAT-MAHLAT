import pytest
from PySide6.QtWidgets import QApplication, QLabel, QPushButton

from agrat.application import RuntimeStatus
from agrat.desktop import MainWindow
from agrat.product_catalog import MODULES


@pytest.fixture
def qt_app() -> QApplication:
    application = QApplication.instance()
    if application is None:
        application = QApplication([])
    return application


def test_navigation_exposes_all_product_areas(qt_app: QApplication) -> None:
    window = MainWindow()
    buttons = window.findChildren(QPushButton, "navButton")

    assert len(buttons) == len(MODULES) == 16
    assert {button.text() for button in buttons} == {module.title for module in MODULES}
    window.close()


def test_unimplemented_module_is_explicitly_non_operational(qt_app: QApplication) -> None:
    window = MainWindow()
    cases_button = next(
        button for button in window.findChildren(QPushButton, "navButton")
        if button.text() == "Správa případů"
    )

    cases_button.click()

    title = next(
        label.text() for label in window.findChildren(QLabel, "pageTitle")
    )
    notice = " ".join(
        label.text() for label in window.findChildren(QLabel, "sectionTitle")
    )
    assert window.current_page_title == "Správa případů"
    assert "ZATÍM NENÍ IMPLEMENTOVÁNA" in notice
    assert window._current_page == "cases"
    window.close()


def test_navigation_keeps_runtime_status_truthful(qt_app: QApplication) -> None:
    status = RuntimeStatus(version="test-version")
    window = MainWindow(status)
    window.findChildren(QPushButton, "navButton")[1].click()

    assert window.runtime_status.version == "test-version"
    assert not window.runtime_status.case_storage_available
    window.close()
