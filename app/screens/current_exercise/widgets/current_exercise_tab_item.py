from kivy.lang.builder import Builder
from kivy.properties import StringProperty
from kivymd.uix.tab import MDTabsItem


class CurrentExerciseTabItem(MDTabsItem):
    tab_icon = StringProperty()
    tab_name = StringProperty()

    Builder.load_file("app/screens/current_exercise/widgets/current_exercise_tab_item.kv")
