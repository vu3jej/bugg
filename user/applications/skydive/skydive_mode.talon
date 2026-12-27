os: mac
mode: user.skydive
-

(open | show | launch | switch to | focus) sky dive:
    user.open_skydive_launcher()

(start | begin) voice:
    user.click_skydive_session_item("Start Voice")

(stop | end) voice:
    user.click_skydive_session_item("Stop Voice")

command mode:
    mode.enable("command")
    mode.disable("dictation")
    mode.disable("user.skydive")

dictation mode:
    mode.enable("command")
    mode.enable("dictation")
    mode.disable("user.skydive")
