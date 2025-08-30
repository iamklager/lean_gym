from kivy.lang.builder import Builder
from kivymd.uix.scrollview import MDScrollView


class CurrentExerciseHistoryChart(MDScrollView):
    Builder.load_file("app/screens/current_exercise/widgets/current_exercise_history_chart.kv")
    ...