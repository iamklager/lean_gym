from kivy.lang.builder import Builder
from kivy.properties import StringProperty, ListProperty, DictProperty
from kivymd.uix.list import MDListItem


class ExerciseToAddListItem(MDListItem):
    Builder.load_file("app/screens/add_exercise/widgets/exercise_to_add_list_item.kv")

    exercise = DictProperty()
    search_keys = ListProperty()
    headline_text = StringProperty()
    supporting_text = StringProperty()
    tertiary_text = StringProperty()

    def __init__(self, **kwargs):
        self.on_select_exercise = kwargs.pop("on_select_exercise", None)
        return super().__init__(**kwargs)

    def on_press(self):
        self.on_select_exercise(self.exercise)
