# about box

import tkinter as tk
import ttkbootstrap as ttk
from tkinter import font as tkfont
from PIL import ImageTk

from ..i18n.strings import *
from ..icons import APP_ICON64 as APP_BITMAP
from .ui import *

from ..repocfg import AppConfig
from ..utility import get_whenever_version, get_image
from ..platform import *

# font sizes
if is_windows():
    FONT_TITLE = 20
    FONT_TXT = 12
    FONT_VER = 9
# elif is_mac():
#     FONT_TITLE = 20
#     FONT_TXT = 12
#     FONT_VER = 9
else:
    FONT_TITLE = 18
    FONT_TXT = 10
    FONT_VER = 8


class AboutBox(ApplicationForm):

    def __init__(self, main=False):
        schedversion = get_whenever_version()
        appversion = UI_APP_VERSION
        size = AppConfig.get("SIZE_ABOUT_BOX")
        assert isinstance(size, tuple)
        super().__init__(UI_ABOUT_TITLE, size, None, (BBOX_CLOSE,), main)
        self._image = ImageTk.PhotoImage(get_image(APP_BITMAP))

        # build the UI: build widgets, arrange them in the box, bind data

        # client area
        area = ttk.Frame(self.contents)
        area.grid(row=0, column=0, sticky=tk.NSEW)
        PAD = WIDGET_PADDING_PIXELS

        # widgets section
        l_aboutImg = ttk.Label(area, image=self._image)
        atxt = ttk.Frame(area)

        l_txtTitle = ttk.Label(
            atxt, text=UI_APP, font=tkfont.Font(size=FONT_TITLE, weight="bold")
        )
        l_txtDesc = ttk.Label(atxt, text=UI_ABOUT_TEXT, font=tkfont.Font(size=FONT_TXT))
        fill1 = ttk.Frame(atxt)
        l_txtAppVer = ttk.Label(
            atxt,
            text="%s: %s" % (UI_ABOUT_APP_VERSION, appversion),
            font=tkfont.Font(slant="italic", size=FONT_VER),
        )
        l_txtTitle.grid(row=0, column=0, sticky=tk.NSEW, padx=PAD, pady=PAD)
        l_txtDesc.grid(row=1, column=0, sticky=tk.NSEW, padx=PAD, pady=PAD)
        fill1.grid(row=2, column=0, sticky=tk.NSEW, padx=PAD, pady=PAD)
        l_txtAppVer.grid(row=3, column=0, sticky=tk.NSEW, padx=PAD, pady=PAD)
        if schedversion:
            l_txtSchedVer = ttk.Label(
                atxt,
                text="%s: %s" % (UI_ABOUT_WHENEVER_VERSION, schedversion),
                font=tkfont.Font(slant="italic", size=FONT_VER),
            )
            l_txtSchedVer.grid(row=4, column=0, sticky=tk.NSEW, padx=PAD, pady=PAD)
        atxt.rowconfigure(2, weight=1)

        # arrange items in the grid
        l_aboutImg.grid(row=0, column=0, sticky=tk.N, padx=PAD, pady=PAD)
        atxt.grid(row=0, column=1, sticky=tk.NSEW, padx=PAD, pady=PAD)

        # expand appropriate sections
        area.columnconfigure(1, weight=1)


# display a simple about box
def show_about_box(main=False):
    box = AboutBox(main)
    box.run()
    del box


# end.
