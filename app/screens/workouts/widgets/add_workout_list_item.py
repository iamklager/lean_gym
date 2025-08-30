from kivy.lang.builder import Builder
from kivymd.uix.list import MDListItem


class AddWorkoutListItem(MDListItem):
    Builder.load_file("app/screens/workouts/widgets/add_workout_list_item.kv")

    def __init__(self, **kwargs):
        self.on_add_workout = kwargs.pop("on_add_workout", None)
        super().__init__(**kwargs)

    def on_press(self):
        self.on_add_workout()
        return super().on_press()
