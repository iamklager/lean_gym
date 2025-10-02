from kivy.lang.builder import Builder
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen

from.widgets import CurrentExerciseTabManager


class ScrCurrentExercise(MDScreen):
    Builder.load_file("app/screens/current_exercise/current_exercise.kv")

    def back_button(self) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        go_to = app.data_handler.screen_manager["previous_screen_que"].pop()
        app.root.ids.screen_manager.current = go_to
        self.ids.tab_manager.ids.tab_contents.index = 0

    def on_enter(self, *args):
        app = MDApp.get_running_app()
        assert app is not None
        if app.root:
            app.data_handler.screen_manager["current_workout_tab_screen"] = self.name
        return super().on_enter(*args)

    def init_ui_values(self, app) -> None:
        unit_intensity = app.data_handler.current_exercise["UnitIntensity"]
        unit_volume = app.data_handler.current_exercise["UnitVolume"]
        self.ids.tab_manager.set_units(unit_intensity=unit_intensity, unit_volume=unit_volume)
        self.ids.tab_manager.ids.tab_contents.index = 0 # This is redundant I think but just to be safe.
        self.ids.tab_manager.ids.history_chart.render_graph(app)
