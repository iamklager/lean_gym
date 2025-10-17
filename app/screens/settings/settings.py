from kivy.lang.builder import Builder
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.transition import MDSlideTransition

from ...settings.constants import PALETTE_PRIMARY_OPTIONS, PAUSE_SOUND_OPTIONS
from .widgets import *


class ScrSettings(MDScreen):
    Builder.load_file("app/screens/settings/settings.kv")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def back_button(self) -> None:
        pass
        #app = MDApp.get_running_app()
        #assert app is not None
        #app.data_handler.screen_manager["came_from_settings"] = True
        #app.root.ids.screen_manager.transition = MDSlideTransition(direction="right")
        #go_to = app.data_handler.screen_manager["current_workout_tab_screen"]
        #go_to = "workouts" if go_to is None else go_to
        #app.root.ids.screen_manager.current = go_to
        #app.root.ids.nav_settings.active = False
        #app.root.ids.nav_workout.active = True
        #app.root.ids.screen_manager.transition = MDSlideTransition(duration=0)

    def init_ui_values(self, app) -> None:
        self.ids.pause_time.update_values(app=app)
        self.ids.pause_vibration.update_values(app=app)
        self.ids.pause_sound.choices = PAUSE_SOUND_OPTIONS.keys()
        self.ids.pause_sound.update_values(app=app)
        self.ids.dark_mode.update_values(app=app)
        self.ids.primary_palette.choices = PALETTE_PRIMARY_OPTIONS
        self.ids.primary_palette.update_values(app=app)
