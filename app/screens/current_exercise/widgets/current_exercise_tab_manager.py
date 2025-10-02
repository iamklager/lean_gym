from kivy.lang.builder import Builder
from kivymd.app import MDApp
from kivymd.uix.tab import MDTabsPrimary
import re

from .current_exercise_tab_item import CurrentExerciseTabItem
from .current_exercise_history_table import CurrentExerciseHistoryTable
from .current_exercise_history_chart import CurrentExerciseHistoryChart
from .current_exercise_table_item import CurrentExerciseTableItem


class CurrentExerciseTabManager(MDTabsPrimary):
    Builder.load_file("app/screens/current_exercise/widgets/current_exercise_tab_manager.kv")

    def set_units(self, unit_intensity: str, unit_volume: str) -> None:
        self.clear_tables()
        self.ids.table_current.set_units(unit_intensity=unit_intensity, unit_volume=unit_volume)
        self.ids.table_last.set_units(unit_intensity=unit_intensity, unit_volume=unit_volume)
        self.ids.input_intensity_hint.text = unit_intensity
        self.ids.input_intensity.focus = True # For some reason the text does not properly update without this.
        self.ids.input_intensity.focus = False
        self.ids.input_volume_hint.text = unit_volume
        self.ids.input_volume.focus = True
        self.ids.input_volume.focus = False
        self.add_last_sets()

    def clear_tables(self) -> None:
        self.ids.table_current.clear_table()
        self.ids.table_last.clear_table()

    def add_current_set(self) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        date, time = app.data_handler.get_date_time()
        intensity = self.ids.input_intensity.text
        intensity = intensity.strip()
        volume = self.ids.input_volume.text
        volume = volume.strip()
        if volume == '' or intensity == '':
            app.message_handler.show_message(message="Fields cannot be empty!", type="Error")
            return
        elif not self.validate_intensity(intensity):
            app.message_handler.show_message(message="Intensity must be a number!", type="Error")
            return
        elif not self.validate_volume(volume):
            app.message_handler.show_message(message="Volume must be a positive number!", type="Error")
            return
        self.ids.table_current.record_set(
            intensity=str(int(intensity)) if float(intensity).is_integer() else intensity,
            volume=str(int(volume)) if float(volume).is_integer() else volume,
            date=date,
            time=time
        )
        self.ids.input_intensity.text = ""
        self.ids.input_volume.text = ""
        app.db_handler.add_set(
            workout=app.data_handler.workout["current_workout"],
            exercise=app.data_handler.current_exercise["Exercise"],
            intensity=intensity,
            volume=volume,
            date=date,
            time=time
        )
        app.db_handler.update_last_session(
            workout=app.data_handler.workout["current_workout"],
            date=date
        )
        self.ids.history_chart.render_graph(app)
        app.message_handler.show_message(message="Added set!", type="Success")
        app.data_handler.pause["start_pause"] = True
        if app.data_handler.settings["PauseTime"] > 0:
            app.data_handler.screen_manager["previous_screen_que"].append("currentexercise")
            app.root.ids.screen_manager.current = "pause"

    def add_last_sets(self) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        exercise_history = app.data_handler.current_exercise["history"]
        if len(exercise_history) > 0:
            last_date = exercise_history[-1]["Date"]
            for set in exercise_history:
                if set["Date"] != last_date:
                    continue
                self.ids.table_last.record_set(
                    intensity=str(int(set["Intensity"]) if set["Intensity"].is_integer() else set["Intensity"]),
                    volume=str(int(set["Volume"]) if set["Volume"].is_integer() else set["Volume"]),
                    date=set["Date"],
                    time='' if set["Time"] is None else set["Time"]
                )
                app.data_handler.current_exercise["last_sets"].append(set)
        current_sets = app.data_handler.current_exercise["current_sets"]
        for set in current_sets:
            self.ids.table_current.record_set(
                intensity=str(int(set["Intensity"]) if set["Intensity"].is_integer() else set["Intensity"]),
                volume=str(int(set["Volume"]) if set["Volume"].is_integer() else set["Volume"]),
                date=set["Date"],
                time=set["Time"]
            )

    def validate_intensity(self, intensity: str) -> bool:
        pattern = re.compile(r"^[+-]?(?:\d+\.\d+|\d+|\.\d+)$")
        return bool(pattern.match(intensity))

    def validate_volume(self, volume: str) -> bool:
        pattern = re.compile(r"^(?:\d+\.\d+|\d+|\.\d+)$")
        return bool(pattern.match(volume))
