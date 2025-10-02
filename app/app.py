from kivy.base import EventLoop
from kivymd.app import MDApp

from .settings.constants import DB_PATH
from .db_handler import DBHandler
from .data_handler import DataHandler
from .message_handler import MessageHandler
from .permission_handler import PermissionHandler
from .file_handler import FileHandler
from .sound_handler import SoundHandler
from .scr_mngr import ScrMngr
from .screens import *


class MainApp(MDApp):
    previous_screen_que: list
    came_from_settings: bool
    workouts: list
    current_workout: str | None
    current_exercises: dict | None
    current_exercise: dict | None
    workout_to_edit: str | None
    exercise_to_edit: dict | None
    settings: dict

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.db_handler = DBHandler(db_path=DB_PATH)
        self.data_handler = DataHandler()
        self.data_handler.settings = self.db_handler.query_all_settings()
        self.data_handler.workouts["all_workouts"] = self.db_handler.query_all_workouts()
        self.message_handler = MessageHandler()
        self.permission_handler = PermissionHandler()
        self.file_handler = FileHandler()
        self.sound_handler = SoundHandler(
            sound=self.data_handler.settings["PauseSound"],
            vibrate_on=self.data_handler.settings["PauseVibration"]
        )

    def build(self):
        sm = ScrMngr()
        sm.ids.screen_manager.add_widget(ScrWorkouts(name="workouts"))
        sm.ids.screen_manager.add_widget(ScrEditWorkout(name="editworkout"))
        sm.ids.screen_manager.add_widget(ScrAddExercise(name="addexercise"))
        sm.ids.screen_manager.add_widget(ScrWorkout(name="workout"))
        sm.ids.screen_manager.add_widget(ScrBodyWeight(name="bodyweight"))
        sm.ids.screen_manager.add_widget(ScrCurrentExercise(name="currentexercise"))
        sm.ids.screen_manager.add_widget(ScrPause(name="pause"))
        sm.ids.screen_manager.add_widget(ScrSettings(name="settings"))
        return sm

    def on_start(self):
        EventLoop.window.bind(on_keyboard=self.hook_keyboard)
        self.root.ids.screen_manager.get_screen("workouts").init_ui_values(app=self)
        self.root.ids.screen_manager.get_screen("addexercise").init_ui_values(app=self)
        self.root.ids.screen_manager.get_screen("bodyweight").init_ui_values(app=self)
        self.root.ids.screen_manager.get_screen("settings").init_ui_values(app=self)
        self.file_handler.create_manager()

    def hook_keyboard(self, window, key, *largs) -> bool:
        # ESCAPE/BACK key logic
        if key == 27:
            self.root.ids.screen_manager.get_screen(self.root.ids.screen_manager.current).back_button()
        return True
