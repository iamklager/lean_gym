from kivy.lang.builder import Builder
from kivy.properties import StringProperty
from kivymd.uix.boxlayout import MDBoxLayout


class CurrentExerciseTableItem(MDBoxLayout):
    Builder.load_file("app/screens/current_exercise/widgets/current_exercise_table_item.kv")
    
    intensity = StringProperty()
    volume = StringProperty()
    date = StringProperty()
    time = StringProperty()