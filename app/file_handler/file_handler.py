from kivy.utils import platform
from kivy.clock import Clock
from kivymd.app import MDApp
from kivymd.uix.filemanager import MDFileManager
from datetime import datetime
import os
import json

class FileHandler():
    """
    THIS IS SO MESSED UP!
    """

    def __init__(self) -> None:
        self.data = None
        self.manager_open = False
        self.file_manager = MDFileManager(
            exit_manager=self.exit_manager, select_path=self.select_path
        )

    def get_default_path(self) -> str:
        if platform == 'linux':
            import os
            return os.path.expanduser("~")
        elif platform == 'android':
            from android.storage import primary_external_storage_path
            return primary_external_storage_path()

    def file_manager_open(self, mode: str):
        self.mode = mode
        self.file_manager.show(
            self.get_default_path()
        )
        self.manager_open = True

    def select_path(self, path: str):
        app = MDApp.get_running_app()
        assert app is not None
        if self.mode == "export":
            if not os.path.isdir(path):
                app.message_handler.show_message(
                    message="Invalid folder!",
                    type="Error"
                )
            else:
                user_data = app.db_handler.export_user_data()
                file_name = datetime.today().strftime("%Y%m%d_%H%M%S") + "_lean_gym_data.json"
                with open(f"{path}/{file_name}", 'w') as f:
                    json.dump(user_data, f, indent=2)
                app.message_handler.show_message(
                    message="Data exported!",
                    type="Success"
                )
        elif self.mode == "import":
            if path.endswith("_lean_gym_data.json") and not os.path.isdir(path):
                with open(path, 'r') as f:
                    user_data = json.load(f)
                app.db_handler.import_user_data(data=user_data)
                app.data_handler.clear_workouts()
                app.data_handler.workouts["all_workouts"] = app.db_handler.query_all_workouts()
                app.root.ids.screen_manager.get_screen("workouts").init_ui_values(app=app)
                app.data_handler.clear_add_exercise()
                app.root.ids.screen_manager.get_screen("addexercise").init_ui_values(app=app)
                app.data_handler.clear_body_weight()
                app.root.ids.screen_manager.get_screen("bodyweight").init_ui_values(app=app)
                #app.data_handler.clear_settings()
                #app.root.ids.screen_manager.get_screen("settings").init_ui_values(app=app)
                app.data_handler.screen_manager["previous_screen_que"] = []
                app.data_handler.screen_manager["current_workout_tab_screen"] = "workouts"
                app.message_handler.show_message(
                    message="Data imported!",
                    type="Success"
                )
            else:
                app.message_handler.show_message(
                    message="Invalid file!",
                    type="Error"
                )
        self.exit_manager()

    def exit_manager(self, *args):
        self.manager_open = False
        self.file_manager.close()
