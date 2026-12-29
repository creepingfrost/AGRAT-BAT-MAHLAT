import pytest
from PySide6.QtWidgets import QApplication, QLabel, QPushButton

from agrat.application import RuntimeStatus
from agrat.desktop import MainWindow
from agrat.product_catalog import MODULES, PRODUCT_MODULES, WORKSPACE_MODULES


@pytest.fixture
def qt_app() -> QApplication:
    application = QApplication.instance()
    if application is None:
        application = QApplication([])
    return application


def test_navigation_matches_product_scope_and_workspace() -> None:
    assert len(PRODUCT_MODULES) == 14
    assert len(WORKSPACE_MODULES) == 2
    assert len(MODULES) == 16


def test_navigation_exposes_all_product_areas(qt_app: QApplication) -> None:
    window = MainWindow()
    buttons = window.findChildren(QPushButton, "navButton")

    assert len(buttons) == len(MODULES)
    assert {button.text() for button in buttons} == {module.title for module in MODULES}
    window.close()


def test_unimplemented_product_module_is_explicitly_non_operational(
    qt_app: QApplication,
) -> None:
    window = MainWindow()
    button = next(
        item
        for item in window.findChildren(QPushButton, "navButton")
          if item.text() == "Spyware Detection"
    )

    button.click()
    qt_app.processEvents()

    notice = " ".join(label.text() for label in window.findChildren(QLabel, "sectionTitle"))
    assert window.current_page_title == "Spyware Detection"
    assert "ZATÍM NENÍ IMPLEMENTOVÁNA" in notice
    assert window._current_page == "spyware"
    window.close()


def test_navigation_keeps_runtime_status_truthful(qt_app: QApplication) -> None:
    status = RuntimeStatus(version="test-version", case_storage_available=False)
    window = MainWindow(status)
    window.findChildren(QPushButton, "navButton")[1].click()

    assert window.runtime_status.version == "test-version"
    assert not window.runtime_status.case_storage_available
    window.close()


def test_copy_status_action_contains_current_page(qt_app: QApplication) -> None:
    window = MainWindow()
    next(
        button
        for button in window.findChildren(QPushButton, "navButton")
          if button.text() == "Forensic Reporting"
    ).click()

    window._copy_status()
    copied = qt_app.clipboard().text()

    assert "Current page: reporting" in copied
    window.close()
