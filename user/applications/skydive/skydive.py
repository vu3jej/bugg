"""Talon app bindings for Skydive."""

from talon import Context, Module, actions, app, ui

if app.platform == 'mac':
    from talon.mac import applescript

BUNDLE_ID = 'com.openai.sky.dive'

mod = Module()
ctx = Context()

mod.apps.skydive = f"""
os: mac
and app.bundle: {BUNDLE_ID}
"""

mod.mode('skydive', desc='Skydive mode')

ctx.matches = 'app:skydive'


@mod.action_class
class Actions:
    """Skydive controls available from any application."""

    def open_skydive_launcher() -> None:
        """Open Skydive or bring its launcher forward."""
        if any(running.bundle == BUNDLE_ID for running in ui.apps()):
            actions.apps.launch(BUNDLE_ID)
            return

        # Launching by bundle ID alone exits immediately on a cold start.
        applescript.run('do shell script "open -b com.openai.codex codex://skydive"')

    def hide_skydive_launcher() -> None:
        """Hide the Skydive launcher."""
        for title in ('Hide Composer', 'Stop Skydive and Hide Composer'):
            menu_item = actions.user.find_skydive_session_item(title)

            if menu_item is not None:
                menu_item.perform('AXPress')
                return

    def find_skydive_session_item(title: str) -> ui.Element | None:
        """Find a Skydive Session menu item by title."""
        try:
            (skydive,) = ui.apps(bundle=BUNDLE_ID)

            menu_bar_item = skydive.children.find_one(
                AXRole='AXMenuBarItem', AXTitle='Session'
            )

            menu_item = menu_bar_item.children.find_one(
                AXRole='AXMenuItem', AXTitle=title, AXEnabled=True
            )

            return menu_item
        except (ValueError, ui.UIErr):
            return None

    def click_skydive_session_item(title: str) -> None:
        """Click a Skydive Session menu item by title."""
        menu_item = actions.user.find_skydive_session_item(title)

        if menu_item is not None:
            menu_item.perform('AXPress')
