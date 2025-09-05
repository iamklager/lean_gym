from kivy.lang.builder import Builder
from kivy.clock import Clock
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from time import time


class ScrPause(MDScreen):
    Builder.load_file("app/screens/pause/pause.kv")

    def back_button(self) -> None:
        pass

    def on_enter(self, *args):
        app = MDApp.get_running_app()
        assert app is not None
        if app.root:
            app.data_handler.screen_manager["current_workout_tab_screen"] = self.name
            if app.data_handler.pause["start_pause"]:
                app.data_handler.pause["start_pause"] = False
                self.start_timer(app)

    def go_back_to_exercise(self) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        go_to = app.data_handler.screen_manager["previous_screen_que"].pop()
        app.root.ids.screen_manager.current = go_to
        Clock.unschedule(self.update_timer)

    def finished_pause(self) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        app.sound_handler.vibrate()
        app.sound_handler.play()
        self.go_back_to_exercise()

    def start_timer(self, app) -> None:
        pause_time = app.data_handler.settings["PauseTime"]
        self.ids.label_pause_time.text = self.int_to_mmss(pause_time)
        self.end_time = time() + pause_time
        Clock.schedule_interval(self.update_timer, 1)

    def update_timer(self, dt) -> None:
        remainder = int(self.end_time - time())
        if remainder > 0:
            self.ids.label_pause_time.text = self.int_to_mmss(remainder)
        else:
            self.ids.label_pause_time.text = "00:00"
            self.finished_pause()

    def int_to_mmss(self, n: int) -> str:
        # Assumes we never have pauses > 60min. Settings screen ensures it.
        mm = n // 60
        ss = n - mm * 60
        mm = f"0{mm}" if mm < 10 else str(mm)
        ss = f"0{ss}" if ss < 10 else str(ss)
        return f"{mm}:{ss}"
