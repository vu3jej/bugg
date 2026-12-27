os: mac
mode: command
-

(open | show | launch | switch to | focus) sky dive:
    user.open_skydive_launcher()

    # Switch to Skydive mode and notify the user.
    mimic("sky dive mode")
    app.notify("Switched to Skydive mode.")

sky dive mode:
    mode.disable("command")
    mode.disable("dictation")
    mode.enable("user.skydive")
