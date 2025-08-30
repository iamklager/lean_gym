from kivy.lang.builder import Builder
from kivy.properties import StringProperty
from kivymd.uix.boxlayout import MDBoxLayout


class BodyWeightTableItem(MDBoxLayout):
    Builder.load_file("app/screens/body_weight/widgets/body_weight_table_item.kv")
    
    body_weight = StringProperty()
    date = StringProperty()
    time = StringProperty()