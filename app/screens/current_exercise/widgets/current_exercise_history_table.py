from kivy.lang.builder import Builder
from kivy.properties import StringProperty
from kivymd.uix.boxlayout import MDBoxLayout

from .current_exercise_table_item import CurrentExerciseTableItem


class CurrentExerciseHistoryTable(MDBoxLayout):
    Builder.load_file("app/screens/current_exercise/widgets/current_exercise_history_table.kv")

    def set_units(self, unit_intensity: str, unit_volume: str) -> None:
        self.ids.intensity_label.text = unit_intensity
        self.ids.volume_label.text = unit_volume

    def record_set(self, intensity: str, volume: str, date: str, time: str) -> None:
        self.ids.list_container.add_widget(
            CurrentExerciseTableItem(
                intensity=intensity,
                volume=volume,
                date=date,
                time=time
            )
        )

    def clear_table(self) -> None:
        self.ids.list_container.clear_widgets()
