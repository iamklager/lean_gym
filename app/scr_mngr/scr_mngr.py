from kivy.lang.builder import Builder
from kivy.properties import BooleanProperty, StringProperty
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.navigationbar import MDNavigationBar, MDNavigationItem
from kivymd.uix.transition import MDSlideTransition

from .widgets import *


class ScrMngr(MDBoxLayout):
    """
    I am using this stupid name because ScreenManager already exists in kivy.
    """

    Builder.load_file("app/scr_mngr/scr_mngr.kv")

    def on_switch_tabs(
        self,
        bar: MDNavigationBar,
        item: MDNavigationItem,
        item_icon: str,
        item_text: str
    ):
        app = MDApp.get_running_app()
        assert app is not None
        if item_text == "Workout":
            if app.data_handler.screen_manager["came_from_settings"]:
                app.data_handler.screen_manager["came_from_settings"] = False
                self.ids.screen_manager.transition = MDSlideTransition(direction="right")
                self.ids.screen_manager.current = app.data_handler.screen_manager["current_workout_tab_screen"]
                self.ids.screen_manager.transition = MDSlideTransition(duration=0)
        elif item_text == "Settings":
            if not app.data_handler.screen_manager["came_from_settings"]:
                app.data_handler.screen_manager["current_workout_tab_screen"] = self.ids.screen_manager.current
                app.data_handler.screen_manager["came_from_settings"] = True
                self.ids.screen_manager.transition = MDSlideTransition(direction="left")
                self.ids.screen_manager.current = "settings"
