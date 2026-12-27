"""Shared macOS Dock utilities."""

from talon import Context, Module, actions, ui

mod = Module()
ctx = Context()

ctx.matches = 'os: mac'


@mod.action_class
class Actions:
    """Dock utilities available to all applications."""

    def find_dock_item(name: str) -> ui.Element | None:
        """Find a Dock item by application name."""

    def click_dock_item(item: ui.Element) -> None:
        """Click a Dock item."""

    def click_dock_item_by_name(name: str) -> None:
        """Click a Dock item by application name."""


@ctx.action_class('user')
class MacActions:
    """Implement macOS Dock utilities."""

    def find_dock_item(name: str) -> ui.Element | None:
        """Find a Dock item by application name."""
        try:
            (dock,) = ui.apps(bundle='com.apple.dock')

            return dock.children.find_one(
                AXTitle=name,
                AXSubrole='AXApplicationDockItem',
            )
        except (ValueError, ui.UIErr):
            return None

    def click_dock_item(item: ui.Element) -> None:
        """Click a Dock item."""
        item.perform('AXPress')

    def click_dock_item_by_name(name: str) -> None:
        """Click a Dock item by application name."""
        item = actions.user.find_dock_item(name)

        if item is not None:
            actions.user.click_dock_item(item)
