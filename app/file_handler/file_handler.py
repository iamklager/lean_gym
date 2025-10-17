from kivy.utils import platform
from kivymd.uix.filemanager import MDFileManager
from kivymd.app import MDApp
import json
import os
from datetime import datetime

if platform == 'android':
    from jnius import autoclass


class FileHandler:
    def __init__(self) -> None:
        self.data = None
        self.manager_open = False
        self.mode = None

    def create_manager(self) -> None:
        self.file_manager = MDFileManager(
            exit_manager=self.exit_manager,
            select_path=self.select_path,
            preview=False
        )
        self.file_manager.ext = [".json", ".JSON"]

    def has_manage_all_files_permission(self) -> bool:
        """Returns True if MANAGE_EXTERNAL_STORAGE is granted"""
        if platform != "android":
            return True

        Environment = autoclass('android.os.Environment')
        return Environment.isExternalStorageManager()

    def request_manage_all_files_permission(self):
        """Launch the settings screen to grant MANAGE_EXTERNAL_STORAGE"""
        Context = autoclass('org.kivy.android.PythonActivity').mActivity
        Uri = autoclass('android.net.Uri')
        Intent = autoclass('android.content.Intent')
        Settings = autoclass('android.provider.Settings')

        intent = Intent(Settings.ACTION_MANAGE_APP_ALL_FILES_ACCESS_PERMISSION)
        intent.addCategory(Intent.CATEGORY_DEFAULT)
        intent.setData(Uri.parse(f"package:{Context.getPackageName()}"))
        Context.startActivity(intent)

    def get_default_path(self) -> str:
        """Returns a valid default path if permission is granted"""
        if platform == "linux":
            return os.path.expanduser("~")
        elif platform == "android":
            Environment = autoclass('android.os.Environment')
            return Environment.getExternalStorageDirectory().getAbsolutePath()

    def file_manager_open(self, mode: str):
        self.mode = mode
        if self.mode == "import":
            self.file_manager.selector = "file"
        elif self.mode == "export":
            self.file_manager.selector = "folder"

        # Android permission handling
        if platform == "android":
            if not self.has_manage_all_files_permission():
                print("Permission not granted. Requesting it now...")
                self.request_manage_all_files_permission()
                return  # Do not open file manager yet

        # Get the default path and open file manager
        default_path = self.get_default_path()
        if default_path:
            self.file_manager.show(default_path)
            self.manager_open = True
        else:
            print("Could not determine default path!")

    def select_path(self, path: str):
        app = MDApp.get_running_app()
        if not app:
            print("No running app found.")
            return

        if self.mode == "export":
            if not os.path.isdir(path):
                app.message_handler.show_message("Invalid folder!", type="Error")
            else:
                user_data = app.db_handler.export_user_data()
                file_name = datetime.today().strftime("%Y%m%d_%H%M%S") + "_lean_gym_data.json"
                with open(f"{path}/{file_name}", 'w') as f:
                    json.dump(user_data, f, indent=2)
                app.message_handler.show_message("Data exported!", type="Success")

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
                app.root.ids.screen_manager.get_screen("bodyweight").ids.history_chart.render_graph(app)
                app.data_handler.screen_manager["previous_screen_que"] = []
                app.data_handler.screen_manager["current_workout_tab_screen"] = "workouts"
                app.message_handler.show_message("Data imported!", type="Success")
            else:
                app.message_handler.show_message("Invalid file!", type="Error")

        self.exit_manager()

    def exit_manager(self, *args):
        self.manager_open = False
        self.file_manager.close()
