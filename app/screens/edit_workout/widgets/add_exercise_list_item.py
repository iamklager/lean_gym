from kivy.lang.builder import Builder
from kivymd.uix.list import MDListItem


class AddExerciseListItem(MDListItem):
    Builder.load_file("app/screens/edit_workout/widgets/add_exercise_list_item.kv")

    def __init__(self, **kwargs):
        self.on_add_exercise = kwargs.pop("on_add_exercise", None)
        super().__init__(**kwargs)

    def on_press(self):
        self.on_add_exercise()
        return super().on_press()
