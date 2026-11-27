import subprocess
from os.path import expanduser

from libqtile import (
    bar,
    hook,
    layout,
    qtile,
    widget,
)
from libqtile.backend.wayland.inputs import InputConfig
from libqtile.config import (
    Click,
    Drag,
    DropDown,
    Group,
    Key,
    KeyChord,
    Match,
    ScratchPad,
    Screen,
)
from libqtile.lazy import lazy

from colorscheme import modus_vivendi


@hook.subscribe.startup_once
def autostart() -> None:
    """Run autostart.sh script at the startup."""
    autostart_script = expanduser("~/.config/autostart.sh")
    _ = subprocess.call(autostart_script)


COLORSCHEME = modus_vivendi
accent_color = COLORSCHEME["white"]
FONT = "IosevkaTerm Nerd Font"
FONTSIZE = 16
MOD = "mod4"
MODS = [MOD, "shift"]
MODC = [MOD, "control"]
TERMINAL = "st"
FILE_MANAGER = "pcmanfm"
EMAIL_CLIENT = "betterbird"
BROWSER = "librewolf"
NOTES = ["rnote", "obsidian", "notes"]
SHELL = "bash"
MY_BASHRC = f"{SHELL} -c 'source {expanduser('~/.bashrc')} "


general_keybinds: list[Key] = [
    Key([MOD], "return", lazy.spawn(TERMINAL), desc="Launch terminal"),
    Key([MOD], "s", lazy.spawn("flameshot gui"), desc="Screenshot"),
    Key([MOD], "q", lazy.window.kill(), desc="Kill focused window"),
    # Key([MOD], "y", lazy.spawn("bash -c 'mpv $(xsel --output --clipboard)'")),
    Key(MODS, "f", lazy.spawn(FILE_MANAGER), desc="Open File Manager"),
    Key(MODC, "r", lazy.reload_config(), desc="Reload config"),
    Key(MODC, "q", lazy.shutdown(), desc="Logout"),
]

window_keybinds: list[Key] = [
    # Focus Window
    Key([MOD], "b", lazy.layout.left(), desc="Move focus left"),
    Key([MOD], "f", lazy.layout.right(), desc="Move focus right"),
    Key([MOD], "n", lazy.layout.down(), desc="Move focus down"),
    Key([MOD], "p", lazy.layout.up(), desc="Move focus up"),
    # Move Windown
    Key(MODS, "b", lazy.layout.shuffle_left(), desc="Move window down"),
    Key(MODS, "f", lazy.layout.shuffle_right(), desc="Move window up"),
    Key(MODS, "n", lazy.layout.shuffle_down(), desc="Move window down"),
    Key(MODS, "p", lazy.layout.shuffle_up(), desc="Move window up"),
    # Resize Window
    Key(MODC, "b", lazy.layout.grow_left(), desc="Grow window left"),
    Key(MODC, "f", lazy.layout.grow_right(), desc="Grow window right"),
    Key(MODC, "n", lazy.layout.grow_down(), desc="Grow window down"),
    Key(MODC, "p", lazy.layout.grow_up(), desc="Grow window up"),
    Key(MODS, "t", lazy.layout.normalize(), desc="Reset window sizes"),
    Key([MOD], "tab", lazy.next_layout(), desc="Next layouts"),
    Key([MOD], "space", lazy.layout.toggle_split(), desc="Toggle split"),
    Key(MODC, "f", lazy.window.floating(), desc="Toggle fullscreen"),
]

launcher_keybinds = [
    KeyChord(
        [MOD],
        "r",
        [
            Key([], "d", lazy.spawn("rofi -show drun"), desc="Launcher drun"),
            Key([], "r", lazy.spawn("rofi -show run"), desc="Launcher run"),
            Key([], "w", lazy.spawn("rofi -show window"), desc="Window launcher"),
            Key(
                [],
                "t",
                lazy.spawn(MY_BASHRC + "&& theme_switch_launcher'"),
                desc="Theme switcher",
            ),
            Key([], "b", lazy.spawn(MY_BASHRC + "&& open_book'"), desc="Book launcher"),
            Key(
                [],
                "p",
                lazy.spawn(MY_BASHRC + "powermenu'"),
                desc="Powermenu launcher",
            ),
        ],
        mode=False,
        name="Launcher",
    ),
]


workspaces = [
    Group("1", label="Note", matches=[Match(wm_class=note) for note in NOTES]),
    Group(
        "2",
        label="Web",
        matches=[
            Match(wm_class=BROWSER),
        ],
    ),
    Group(
        "3",
        label="Dev",
        matches=[Match(wm_class="code")],
    ),
    Group("4", label="Game", matches=[Match(wm_class="steam"), Match(wm_class="ESDE")]),
    Group(
        "5",
        label="Sys",
        matches=[
            Match(wm_class="easyeffects"),
            Match(wm_class="OpenTabletDriver.UX"),
        ],
    ),
    Group("7", label="Virt", matches=[Match(wm_class="virt-manager")]),
]

scratchpad = ScratchPad(
    "scratchpad",
    [
        DropDown(
            "volume",
            "pavucontrol",
            width=0.8,
            height=0.8,
            x=0.1,
            y=0.1,
            opacity=1,
            on_focus_lost_hide=False,
        ),
        DropDown(
            "email",
            f"{EMAIL_CLIENT}",
            width=0.8,
            height=0.8,
            x=0.1,
            y=0.1,
            opacity=1,
            on_focus_lost_hide=False,
        ),
        DropDown(
            "monitor",
            f"{TERMINAL} -c btop -e btop",
            width=0.8,
            height=0.8,
            x=0.1,
            y=0.1,
            opacity=0.9,
        ),
        DropDown(
            "tfm",
            f"{TERMINAL} -c yazi -e yazi",
            width=0.8,
            height=0.8,
            x=0.1,
            y=0.1,
            opacity=0.9,
        ),
        DropDown(
            "nm",
            f"{TERMINAL} -c nmtui -e nmtui",
            width=0.8,
            height=0.8,
            x=0.1,
            y=0.1,
            opacity=0.9,
        ),
    ],
)


scratchpad_bindinds = [
    Key([MOD], "c", lazy.group["scratchpad"].dropdown_toggle("cmus")),
    Key([MOD], "v", lazy.group["scratchpad"].dropdown_toggle("volume")),
    Key([MOD], "m", lazy.group["scratchpad"].dropdown_toggle("monitor")),
    Key([MOD], "e", lazy.group["scratchpad"].dropdown_toggle("email")),
    Key([MOD], "f", lazy.group["scratchpad"].dropdown_toggle("tfm")),
    Key([MOD], "w", lazy.group["scratchpad"].dropdown_toggle("nm")),
]

keys = general_keybinds + window_keybinds + launcher_keybinds + scratchpad_bindinds

for i in workspaces:
    keys.extend(
        [
            Key(
                [MOD],
                i.name,
                lazy.group[i.name].toscreen(),
                desc=f"Switch to group {i.name}",
            ),
            Key(
                MODS,
                i.name,
                lazy.window.togroup(i.name, switch_group=True),
                desc=f"Switch to & move focused window to group {i.name}",
            ),
        ]
    )

groups = workspaces + [scratchpad]

line_groupbox = widget.GroupBox(
    font=FONT,
    fontsize=FONTSIZE,
    padding=5,
    center_aligned=True,
    disable_drag=True,
    use_mouse_wheel=False,
    hide_unused=True,
    highlight_method="line",
    highlight_color=COLORSCHEME["background"],
    active=COLORSCHEME["foreground"],
    this_current_screen_border=accent_color,
    urgent_border=accent_color,
)
block_groupbox = widget.GroupBox(
    font=FONT,
    fontsize=FONTSIZE,
    padding=5,
    center_aligned=True,
    disable_drag=True,
    use_mouse_wheel=False,
    hide_unused=True,
    highlight_method="block",
    highlight_color=COLORSCHEME["background"],
    active=COLORSCHEME["foreground"],
    this_current_screen_border=accent_color,
    urgent_border=accent_color,
    block_highlight_text_color=COLORSCHEME["background"],
)
spacer = widget.Spacer()
player = widget.Mpris2(
    name="librewolf",
    objname="org.mpris.MediaPlayer2.firefox.instance_1_772157",
    font=FONT,
    fontsize=FONTSIZE,
    padding=5,
    foreground=COLORSCHEME["foreground"],
    format="{xesam:title} - {xesam:artist}",
    poll_interval=2,
)
clock = widget.Clock(
    font=FONT,
    fontsize=FONTSIZE,
    padding=5,
    foreground=COLORSCHEME["foreground"],
    format="%a %d %b %I:%M:%S",
)
battery = widget.Battery(
    font=FONT,
    fontsize=FONTSIZE,
    padding=5,
    foreground=COLORSCHEME["foreground"],
    format="{char} {percent:2.0%} {hour:d}:{min:02d} {watt:.1f} W",
    charging_char="󰂄",
    discharging_char="v",
    full_char="󰁹",
    full_short_text="󰁹",
    low_percentage=0.2,
    low_foreground=accent_color,
    empty_char="󰂎",
    empty_short_text="󰂎",
    unknown_char="󰂃",
    update_interval=10,
)
volume = widget.Volume(
    font=FONT,
    fontsize=FONTSIZE,
    padding=5,
    foreground=COLORSCHEME["foreground"],
    fmt="Vol: {}",
)
current_layout = widget.CurrentLayout(
    padding=5, mode="icon", foreground=COLORSCHEME["foreground"], scale=0.8
)
sys_tray = widget.Systray()

widgets = [
    block_groupbox,
    spacer,
    clock,
    spacer,
    battery,
    volume,
    current_layout,
    sys_tray,
]

screens = [
    Screen(
        top=bar.Bar(
            widgets,
            25,
            background=COLORSCHEME["background"],
            margin=0,
            border_width=0,
            opacity=1.0,
        )
    )
]

layouts = [
    layout.Columns(
        border_focus=accent_color,
        border_normal=COLORSCHEME["background"],
        border_width=2,
    ),
    # layout.Bsp(
    #     border_focus=COLORSCHEME["foreground"],
    #     border_normal=COLORSCHEME["background"],
    #     border_width=2,
    # ),
    layout.Max(
        border_focus=accent_color,
        border_normal=COLORSCHEME["background"],
        border_width=2,
    ),
    # Try more layouts by unleashing below layouts.
    # layout.Stack(),
    # layout.Matrix(),
    # layout.MonadTall(),
    # layout.MonadWide(),
    # layout.RatioTile(),
    # layout.Tile(),
    # layout.TreeTab(),
    # layout.VerticalTile(),
    # layout.Zoomy(),
]

# Drag floating layouts.
mouse = [
    Drag(
        [MOD],
        "Button1",
        lazy.window.set_position_floating(),
        start=lazy.window.get_position(),
    ),
    Drag(
        [MOD],
        "Button3",
        lazy.window.set_size_floating(),
        start=lazy.window.get_size(),
    ),
    Click([MOD], "Button2", lazy.window.bring_to_front()),
]

dgroups_key_binder = None
dgroups_app_rules: list = []
follow_mouse_focus = True
bring_front_click = False
floats_kept_above = True
cursor_warp = False
floating_layout = layout.Floating(
    float_rules=[
        # Run the utility of `xprop` to see the wm class and name of an X client.
        *layout.Floating.default_float_rules,
        Match(wm_class="confirmreset"),  # gitk
        Match(wm_class="makebranch"),  # gitk
        Match(wm_class="maketag"),  # gitk
        Match(wm_class="ssh-askpass"),  # ssh-askpass
        Match(title="branchdialog"),  # gitk
        Match(title="pinentry"),  # GPG key password entry
    ]
)
auto_fullscreen = True
focus_on_window_activation = "smart"
focus_previous_on_window_remove = False
reconfigure_screens = True

# How long (in seconds) to wait after a screen change event before firing the
# screen_change hook, coalescing bursts of events into a single one.
screen_change_debounce_timeout = 1

# If things like steam games want to auto-minimize themselves when losing
# focus, should we respect this or not?
auto_minimize = True

# When using the Wayland backend, this can be used to configure input devices.
wl_input_rules = None

# xcursor theme (string or None) and size (integer) for Wayland backend
wl_xcursor_theme = None
wl_xcursor_size = 24

idle_timers = []  # type: list
idle_inhibitors = []  # type: list

# XXX: Gasp! We're lying here. In fact, nobody really uses or cares about this
# string besides java UI toolkits; you can see several discussions on the
# mailing lists, GitHub issues, and other WM documentation that suggest setting
# this string if your java app doesn't work correctly. We may as well just lie
# and say that we're a working one by default.
#
# We choose LG3D to maximize irony: it is a 3D non-reparenting WM written in
# java that happens to be on java's whitelist.
wmname = "LG3D"

if qtile.core.name == "wayland":
    wl_input_rules = {
        "type:keyboard": InputConfig(
            kb_options="caps:escape",
            kb_repeat_rate=30,
            kb_repeat_delay=250,
        ),
        "type:touchpad": InputConfig(
            left_handed=False,
            drag=True,
            tap=True,
            dwt=False,
            pointer_accel=False,
            natural_scroll=True,
        ),
    }
