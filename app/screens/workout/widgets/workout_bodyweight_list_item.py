from kivy.lang.builder import Builder
from kivymd.app import MDApp
from kivymd.uix.list import MDListItem


class WorkoutBodyWeightListItem(MDListItem):
    Builder.load_file("app/screens/workout/widgets/workout_bodyweight_list_item.kv")

