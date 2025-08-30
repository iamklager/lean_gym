from kivy.lang.builder import Builder
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.stacklayout import MDStackLayout


class BodyWeightHistoryTable(MDBoxLayout):
    Builder.load_file("app/screens/body_weight/widgets/body_weight_history_table.kv")
    ...