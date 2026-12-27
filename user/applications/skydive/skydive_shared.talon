os: mac
mode: all
-

# Hiding the composer may end the active session.
(flip | click | toggle) sky dive:
    user.click_dock_item_by_name("Skydive")

hide sky dive:
    user.hide_skydive_launcher()
