from kivy.lang.builder import Builder
from kivy.properties import StringProperty
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout


class PauseVibration(MDBoxLayout):
    Builder.load_file("app/screens/settings/widgets/pause_vibration.kv")

    setting = StringProperty()

    def update_values(self, app) -> None:
        self.ids.check_box.active = bool(app.data_handler.settings[self.setting])

    def confirm_selection(self):
        app = MDApp.get_running_app()
        assert app is not None
        selected = int(self.ids.check_box.active)
        app.data_handler.settings[self.setting] = selected
        app.sound_handler.vibrate_on = selected
        app.db_handler.update_setting(self.setting, selected)
