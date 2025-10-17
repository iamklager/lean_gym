from kivy.lang.builder import Builder
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout


class ExportData(MDBoxLayout):
    Builder.load_file("app/screens/settings/widgets/export_data.kv")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def export_user_data(self) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        app.permission_handler.require_write_storage()
        if not app.permission_handler.check_write_storage():
            return
        app.file_handler.file_manager_open(mode="export")
