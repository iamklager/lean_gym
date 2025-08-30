from kivy.lang.builder import Builder
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout


class ImportData(MDBoxLayout):
    Builder.load_file("app/screens/settings/widgets/import_data.kv")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def import_user_data(self) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        app.permission_handler.require_read_storage()
        print(app.permission_handler.check_read_storage())
        if not app.permission_handler.check_read_storage():
            return
        app.file_handler.file_manager_open(mode="import")
