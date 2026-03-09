from PySide6.QtCore import Qt
from app import MainWindow


def test_button_click_changes_label(qtbot):
    window = MainWindow()
    window.show()

    qtbot.addWidget(window)

    assert window.label.text() == "未点击"

    qtbot.mouseClick(window.button, Qt.LeftButton)

    assert window.label.text() == "已点击"