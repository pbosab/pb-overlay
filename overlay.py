#!/usr/bin/env python3

import gi
import sys
import subprocess

gi.require_version("Gtk", "3.0")
gi.require_version("GtkLayerShell", "0.1")

from gi.repository import Gtk, GLib, GtkLayerShell

class OverlayWindow(Gtk.Window):
    def __init__(self):
        super().__init__()

        self.set_decorated(False)
        self.set_resizable(False)

        GtkLayerShell.init_for_window(self)

        GtkLayerShell.set_layer(
            self,
            GtkLayerShell.Layer.TOP
        )

        GtkLayerShell.set_anchor(
            self,
            GtkLayerShell.Edge.TOP,
            True
        )

        GtkLayerShell.set_anchor(
            self,
            GtkLayerShell.Edge.LEFT,
            True
        )

        GtkLayerShell.set_margin(
            self,
            GtkLayerShell.Edge.TOP,
            20
        )

        GtkLayerShell.set_margin(
            self,
            GtkLayerShell.Edge.LEFT,
            20
        )

        # Click-through keyboard
        GtkLayerShell.set_keyboard_mode(
            self,
            GtkLayerShell.KeyboardMode.NONE
        )

        box = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=8
        )

        box.set_border_width(16)

        self.label = Gtk.Label(label="Loading...")
        self.label.set_xalign(0)

        box.add(self.label)

        self.add(box)

        css = Gtk.CssProvider()
        css.load_from_data(b"""
        window {
            background: rgba(20,20,20,0.85);
            border-radius: 14px;
        }

        label {
            color: white;
            font-size: 16px;
            font-family: monospace;
        }
        """)

        screen = self.get_screen()

        Gtk.StyleContext.add_provider_for_screen(
            screen,
            css,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

        GLib.timeout_add_seconds(1, self.update_info)

        self.update_info()

    def update_info(self):
        #mem = subprocess.check_output(
        #    sys.argv[1],
        #    shell=True,
        #    text=True
        #).strip()
        mem = sys.argv[1]
        self.label.set_text(f"{mem}")

        return True

if len(sys.argv) < 1:
    print("at least 1 arguments. -c 'text' or -d")
    quit()
if len(sys.argv) == 2:
    print("giusto")
    print(sys.argv[1])
    if sys.argv[1] == "-d":
        print("d")
        quit()

win = OverlayWindow()
#win.connect("destroy", Gtk.main_quit)
win.show_all()

Gtk.main()
