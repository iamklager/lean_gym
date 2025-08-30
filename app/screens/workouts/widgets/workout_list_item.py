from kivy.lang.builder import Builder
from kivy.properties import StringProperty
from kivy.clock import Clock
from kivymd.uix.list import MDListItem
from kivymd.uix.menu import MDDropdownMenu


class WorkoutListItem(MDListItem):
    Builder.load_file("app/screens/workouts/widgets/workout_list_item.kv")

    workout = StringProperty()
    last_session = StringProperty()

    long_press_time = .5
    long_press_trigger = None
    long_pressed = False

    def __init__(self, **kwargs):
        self.on_start_workout = kwargs.pop("on_start_workout", None)
        self.on_edit_workout = kwargs.pop("on_edit_workout", None)
        self.on_delete_workout = kwargs.pop("on_delete_workout", None)
        super().__init__(**kwargs)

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
                "on_press": lambda x = option: self.menu_callback(x)
            } for option in ["Edit", "Delete"]
        ]
        self.menu = MDDropdownMenu(
            caller = self,
            items = menu_items
        )
        self.menu.open()

    def menu_callback(self, option):
        if option == "Edit":
            self.on_edit_workout(self.workout)
        elif option == "Delete":
            self.on_delete_workout(self.workout)
        self.menu.dismiss()

    def on_release(self):
        self.on_start_workout(self.workout)
        return super().on_release()
