from kivy.lang.builder import Builder
from kivy.properties import StringProperty
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout


class PauseTime(MDBoxLayout):
    Builder.load_file("app/screens/settings/widgets/pause_time.kv")

    setting = StringProperty()
    minutes = StringProperty("01")
    seconds = StringProperty("00")

    def encode_time(self, seconds: int) -> tuple:
        mm = seconds // 60
        ss = seconds - (mm * 60)
        mm = str(int(mm))
        ss = str(int(ss))
        mm = '0' + mm if len(mm) == 1 else mm
        ss = '0' + ss if len(ss) == 1 else ss
        return mm, ss

    def decode_time(self, minutes: str, seconds: str) -> int:
        return 60 * int(minutes) + int(seconds)

    def update_values(self, app) -> None:
        self.raw_time = app.data_handler.settings[self.setting]
        self.ids.time_minutes.text, self.ids.time_seconds.text = self.encode_time(self.raw_time)

    def changed_pause_time(self, minutes: str, seconds: str) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        if not self.validate_time_string(minutes) or not self.validate_time_string(seconds):
            self.ids.time_minutes.text, self.ids.time_seconds.text = self.encode_time(self.raw_time)
            app.message_handler.show_message(message="Invalid options!", type="Error")
        else:
            self.raw_time = self.decode_time(minutes, seconds)
            self.ids.time_minutes.text, self.ids.time_seconds.text = self.encode_time(self.raw_time) # This just ensures two-digit numbers.
            app.db_handler.update_setting(self.setting, self.raw_time)
            app.data_handler.settings["PauseTime"] = self.raw_time

    def validate_time_string(self, time: str) -> bool:
        # Could have made the more readable.
        return False if not time.isdigit() or len(time) > 2 or int(time) > 60 else True
