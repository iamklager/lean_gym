from kivy.lang.builder import Builder
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen

from .widgets import *


class ScrWorkouts(MDScreen):
    Builder.load_file("app/screens/workouts/workouts.kv")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.items = {}

    def back_button(self) -> None:
        pass

    def on_enter(self, *args):
        app = MDApp.get_running_app()
        assert app is not None
        if app.root:
            app.data_handler.screen_manager["current_workout_tab_screen"] = self.name
        return super().on_enter(*args)

    def init_ui_values(self, app) -> None:
        self.ids.list_container.clear_widgets()
        for workout in app.data_handler.workouts["all_workouts"]:
            item = WorkoutListItem(
                workout = workout["Workout"],
                last_session = workout["LastSession"],
                on_start_workout = self.start_workout,
                on_edit_workout = self.edit_workout,
                on_delete_workout = self.delete_workout
            )
            self.ids.list_container.add_widget(item)
            self.items[workout["Workout"]] = item
        self.ids.list_container.add_widget(AddWorkoutListItem(
            on_add_workout=self.add_workout
        ))

    def add_workout(self) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        app.data_handler.screen_manager["previous_screen_que"].append(self.name)
        app.root.ids.screen_manager.get_screen("editworkout").init_ui_values()
        app.data_handler.edit_workout["workout_to_edit"] = None
        app.root.ids.screen_manager.current = "editworkout"

    def start_workout(self, workout: str) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        workout_contents = app.db_handler.query_workout_contents(workout)
        app.data_handler.screen_manager["previous_screen_que"].append(self.name)
        app.data_handler.workout["current_workout"] = workout
        app.data_handler.workout["workout_contents"] = workout_contents
        app.root.ids.screen_manager.get_screen("workout").init_ui_values(app=app)
        app.root.ids.screen_manager.current = "workout"

    def edit_workout(self, workout: str) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        workout_contents = app.db_handler.query_workout_contents(workout)
        app.data_handler.edit_workout["workout_contents"] = workout_contents
        app.data_handler.screen_manager["previous_screen_que"].append(self.name)
        app.root.ids.screen_manager.get_screen("editworkout").init_ui_values(workout, workout_contents)
        app.data_handler.edit_workout["workout_to_edit"] = workout
        app.root.ids.screen_manager.current = "editworkout"

    def delete_workout(self, workout: str) -> None:
        self.ids.list_container.remove_widget(self.items[workout])
        self.items = [item for item in self.items if item != self.items[workout]]
        app = MDApp.get_running_app()
        assert app is not None
        app.data_handler.delete_workout(workout)
        app.db_handler.delete_workout(workout)
        app.message_handler.show_message(message=f"Deleted workout: {workout}", type="Success")
