from kivy.lang.builder import Builder
from kivy.properties import DictProperty
from kivy.clock import Clock
from kivymd.uix.list import MDListItem
from kivymd.uix.menu import MDDropdownMenu


class ExerciseListItem(MDListItem):
    Builder.load_file("app/screens/edit_workout/widgets/exercise_list_item.kv")

    exercise = DictProperty()

    long_press_time = .5
    long_press_trigger = None
    long_pressed = False

    def __init__(self, **kwargs):
        self.on_replace_exercise = kwargs.pop("on_replace_exercise", None)
        self.on_delete_exercise = kwargs.pop("on_delete_exercise", None)
        return super().__init__(**kwargs)

    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos):
            self.long_pressed = False
            self.long_press_trigger = Clock.schedule_once(self.do_long_press, self.long_press_time)
        return super().on_touch_down(touch)

    def on_touch_up(self, touch):
        if self.long_press_trigger:
            self.long_press_trigger.cancel()
            self.long_press_trigger = None
        if self.long_pressed:
            self.long_pressed = False
            return True
        return super().on_touch_up(touch)

    def do_long_press(self, dt):
        self.long_pressed = True
        self.open_menu()

    def open_menu(self):
        menu_items = [
            {
                "text": option,
                "on_press": lambda x = option: self.menu_callback(x),
            } for option in ["Replace", "Delete"]
        ]
        self.menu = MDDropdownMenu(
            caller = self,
            items = menu_items
        )
        self.menu.open()

    def menu_callback(self, option):
        if option == "Replace":
            self.on_replace_exercise(self.exercise)
        elif option == "Delete":
            self.on_delete_exercise(self.exercise)
        self.menu.dismiss()

    def set_headline_text(self):
        pre = f"{self.exercise['Spec1']} " if len(self.exercise['Spec1']) > 0 else ''
        post = self.exercise["Exercise"]
        text = f"{pre}{post}"
        return text if text != '' else ' '

    def set_supporting_text(self):
        pre = f"{self.exercise['Spec2']}: " if len(self.exercise['Spec2']) > 0 else ''
        post = self.exercise['Spec3'] if len(self.exercise['Spec3']) > 0 else ''
        text = f"{pre}{post}"
        return text if text != '' else ' '

    def set_tertiary_text(self):
        text = self.exercise['Spec4'] if len(self.exercise['Spec4']) > 0 else ''
        return text if text != '' else ' '
