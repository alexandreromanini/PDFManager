import re
from pathlib import Path

import pytest
from PySide6.QtWidgets import QFileDialog, QPushButton, QToolButton
from test_ui_annotations import _discard_all

from pdfmanager.ui import theme
from pdfmanager.ui.icons import ICON_DIR, TOOLS
from pdfmanager.ui.main_window import MainWindow
from pdfmanager.ui.viewer import Tool

SRC = Path(__file__).parent.parent / "src" / "pdfmanager"


@pytest.fixture
def win(qtbot):
    w = MainWindow()
    qtbot.addWidget(w, before_close_func=_discard_all)
    w.resize(1280, 800)
    w.show()
    return w


def test_every_icon_exists():
    names = set(TOOLS.values())
    for path in (SRC / "ui").glob("*.py"):  # icon("nom") et icon_name="nom"
        names |= set(re.findall(r'icon(?:_name)?\(?=?\s*"([a-z0-9-]+)"', path.read_text()))
    assert [n for n in names if not (ICON_DIR / f"{n}.svg").exists()] == []


def test_no_em_dash_in_interface():
    """Préférence de l'utilisateur : « - » plutôt que le tiret long."""
    assert [p.name for p in SRC.rglob("*.py") if "—" in p.read_text(encoding="utf-8")] == []


def test_home_then_document_and_tab_strip(qtbot, win, sample_pdf, tmp_path):
    shell = win.shell
    assert shell.stack.currentIndex() == 0 and shell.home_button.isChecked()
    win.settings.setValue("recent", [str(sample_pdf)])
    shell.show_home()
    recents = [b for b in shell.home.scroll.findChildren(QPushButton)
               if b.objectName() == "Recent"]
    assert len(recents) == 1
    recents[0].click()
    assert shell.stack.currentIndex() == 1 and shell.strip.count() == 1
    assert shell.strip.tabText(0) == sample_pdf.name and not shell.home_button.isChecked()

    other = tmp_path / "autre.pdf"
    other.write_bytes(sample_pdf.read_bytes())
    win.open_path(other)
    assert shell.strip.count() == 2 and shell.strip.currentIndex() == 1
    shell.strip.setCurrentIndex(0)
    assert win.current_tab().doc.path == sample_pdf
    shell.home_button.click()
    assert shell.stack.currentIndex() == 0 and shell.strip.property("home")
    shell.strip.tabBarClicked.emit(1)
    assert shell.stack.currentIndex() == 1
    shell.strip.tabCloseRequested.emit(1)
    shell.strip.tabCloseRequested.emit(0)
    assert win.tabs.count() == 0 and shell.stack.currentIndex() == 0


def test_catalog_search_and_tool_pages(qtbot, win, sample_pdf, monkeypatch):
    shell = win.shell

    def shown():
        return [r.text_ for _, rows in shell._groups for r in rows
                if r.isVisibleTo(r.parentWidget())]

    shell.tool_search.setText("ecran")  # sans accent : « Plein écran », ex-menu « ⋯ »
    assert shown() == ["Plein écran"]
    shell.tool_search.setText("zzz")
    assert shown() == []
    shell.tool_search.setText("proteger")  # sans accent : « Protéger »
    assert shown() == ["Protéger par mot de passe"]
    shell.tool_search.clear()

    opened = []
    monkeypatch.setattr(QFileDialog, "getOpenFileNames",
                        lambda *a, **k: opened.append(1) or ([], ""))
    shell.open_entry(shell.entry("comment-highlight"))  # sans document : propose d'en ouvrir un
    assert opened and shell.panel.currentIndex() == 0

    win.open_path(sample_pdf)
    # section « Commenter » du catalogue : l'outil choisi ouvre son panneau, déjà sélectionné
    assert [e.text for e in dict(shell.entries)["Commenter"]][:3] == ["Surligner", "Souligner",
                                                                       "Barrer"]
    shell.open_entry(shell.entry("comment-ink"))
    page = shell.pages["comment"]
    assert shell.panel.currentWidget() is page and win.annotator.tool is Tool.INK
    tiles = {b.toolTip(): b for b in page.findChildren(QToolButton) if b.objectName() == "Tile"}
    assert tiles[Tool.INK.value].isChecked()
    shell.show_catalog()
    shell.open_entry(shell.entry("comment-highlight"))
    assert win.annotator.tool is Tool.HIGHLIGHT and tiles[Tool.HIGHLIGHT.value].isChecked()
    shell.swatches[1][0].click()  # vert
    assert win.annotator.color().name().upper() == shell.swatches[1][1]
    shell.show_catalog()  # retour : outil de sélection
    assert shell.panel.currentIndex() == 0 and win.annotator.tool is Tool.SELECT

    shell.open_entry(shell.entry("organize"))
    assert win.current_tab().sidebar.currentWidget() is win.current_tab().sidebar.thumbs
    shell.open_entry(shell.entry("sign"))
    assert win.current_tab().sidebar.currentWidget() is win.current_tab().sidebar.signatures


def test_theme_toggle_recolors(qtbot, win):
    win.apply_theme("light")
    assert not theme.dark and win.shell.theme_button.toolTip() == "Thème sombre"
    win.shell.theme_button.click()
    assert theme.dark and win.settings.value("theme") == "dark"
    assert theme.color("layer").name().upper() == theme.DARK["layer"]
    win.apply_theme("light")


def test_status_messages_become_toasts(qtbot, win):
    win.statusBar().showMessage("Document enregistré")
    assert win.shell.toast.isVisible() and win.shell.toast.text() == "Document enregistré"
    assert not win.statusBar().isVisible()


def test_logo(qtbot):
    from pdfmanager.ui.icons import logo

    assert not logo().isNull() and logo().availableSizes()
    assert (SRC.parent.parent / "packaging" / "pdfmanager.ico").stat().st_size > 10_000


def test_keyboard_focus_is_visible(qtbot):
    """Accessibilité : contour de focus sur les boutons ; les lignes et cartes ne prennent
    le focus qu'au clavier (pas de contour après un clic)."""
    from PySide6.QtCore import Qt
    from PySide6.QtWidgets import QApplication

    from pdfmanager.ui.shell import Row

    w = MainWindow()
    qtbot.addWidget(w)
    css = QApplication.instance().styleSheet()
    assert "QPushButton:focus" in css and "QToolButton:focus" in css
    assert Row("Outil", "house").focusPolicy() == Qt.FocusPolicy.TabFocus


def test_comments_menu_lists_only_comment_tools(qtbot):
    """Le menu Commentaires listait les 28 outils (Recadrer, Placer l'image, Champ texte…)."""
    from pdfmanager.ui.viewer import COMMENT_TOOLS

    w = MainWindow()
    qtbot.addWidget(w)
    menu = next(a.menu() for a in w.main_menu.actions() if a.text() == "&Commentaires")
    tools = [a.data() for a in menu.actions() if isinstance(a.data(), Tool)]
    assert tools == list(COMMENT_TOOLS)


def test_sidebar_checkbox_follows_tools(qtbot, sample_pdf):
    """Rail masqué par F4 puis réaffiché par un outil : la case suit (un seul F4 suffit)."""
    w = MainWindow()
    qtbot.addWidget(w, before_close_func=_discard_all)
    w.show()
    tab = w.open_path(sample_pdf)
    w.act_sidebar.trigger()
    assert tab.sidebar.isHidden() and not w.act_sidebar.isChecked()
    w.shell.open_entry(w.shell.entry("organize"))
    assert not tab.sidebar.isHidden() and w.act_sidebar.isChecked()
    w.act_sidebar.trigger()
    assert tab.sidebar.isHidden()


def test_tool_panels_scroll_and_long_labels_elide(qtbot, sample_pdf):
    """Petite fenêtre : le panneau défile au lieu d'être coupé ; libellé trop long abrégé
    avec le texte complet en info-bulle."""
    from PySide6.QtWidgets import QScrollArea

    from pdfmanager.ui.shell import Row

    w = MainWindow()
    qtbot.addWidget(w, before_close_func=_discard_all)
    w.resize(800, 600)
    w.show()
    w.open_path(sample_pdf)
    w.shell.open_entry(w.shell.entry("organize"))
    page = w.shell.panel.currentWidget()
    assert isinstance(page, QScrollArea) and page.verticalScrollBar().maximum() > 0
    long = next(r for r in page.findChildren(Row) if r.text_.startswith("En-tête"))
    assert long.caption.text().endswith("…") and long.toolTip() == long.text_


def test_text_contrast_meets_wcag_aa():
    """Accessibilité : textes du thème à 4,5:1 au moins sur leur fond (WCAG AA)."""
    def lum(h):
        r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
        f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4  # noqa: E731
        return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)

    def ratio(a, b):
        hi, lo = sorted((lum(a), lum(b)), reverse=True)
        return (hi + 0.05) / (lo + 0.05)

    for t in (theme.LIGHT, theme.DARK):
        for fg, bg in (("text", "window"), ("text2", "window"), ("text2", "layer"),
                       ("accent_on_soft", "accent_soft"), ("placeholder", "control"),
                       ("accent_text", "accent")):
            assert ratio(t[fg], t[bg]) >= 4.5, (fg, bg, ratio(t[fg], t[bg]))
