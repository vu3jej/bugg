"""Wispr Flow dictation actions."""

from talon import Context, Module, actions

mod = Module()
ctx = Context()
ctx.matches = 'os: mac'

mod.tag('recording', desc='Recording is active')


@mod.action_class
class Actions:
    """Actions used to control Wispr Flow dictation state."""

    def start_dictation() -> None:
        """Start Wispr Flow dictation with Talon speech recognition disabled."""

    def stop_dictation() -> None:
        """Stop Wispr Flow dictation and re-enable Talon speech recognition."""

    def cancel_dictation() -> None:
        """Cancel dictation using Escape, then re-enable speech and clear context."""


@ctx.action_class('user')
class MacActions:
    """Implement Wispr Flow dictation actions on macOS."""

    def start_dictation() -> None:
        ctx.tags = ['user.recording']
        actions.speech.disable()
        actions.key('fn-space')

    def stop_dictation() -> None:
        actions.key('fn-space')
        actions.speech.enable()
        ctx.tags = []

    def cancel_dictation() -> None:
        actions.key('escape')
        actions.speech.enable()
        ctx.tags = []
