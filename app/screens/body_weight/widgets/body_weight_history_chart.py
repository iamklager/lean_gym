from kivy.lang.builder import Builder
from kivymd.uix.scrollview import MDScrollView


class BodyWeightHistoryChart(MDScrollView):
    Builder.load_file("app/screens/body_weight/widgets/body_weight_history_chart.kv")
    ...