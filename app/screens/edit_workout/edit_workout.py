from kivy.lang.builder import Builder
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen

from .widgets import *


class ScrEditWorkout(MDScreen):
    Builder.load_file("app/screens/edit_workout/edit_workout.kv")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.items = []

    def back_button(self) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        app.data_handler.clear_edit_workout()
        go_to = app.data_handler.screen_manager["previous_screen_que"].pop()
        app.root.ids.screen_manager.current = go_to

    def on_enter(self, *args):
        app = MDApp.get_running_app()
        assert app is not None
        if app.root:
            app.data_handler.screen_manager["current_workout_tab_screen"] = self.name
        return super().on_enter(*args)

    def init_ui_values(self, workout: str="", exercises: list=[]) -> None:
        self.items = []
        self.ids.list_container.clear_widgets()
        self.ids.workout_name.text = workout
        for exercise in exercises:
            item = ExerciseListItem(
                exercise = exercise,
                on_replace_exercise = self.go_to_exercise_selection,
                on_delete_exercise = self.delete_exercise
            )
            self.ids.list_container.add_widget(item)
            self.items.append(item)
        self.ids.list_container.add_widget(AddExerciseListItem(
            on_add_exercise = self.go_to_exercise_selection
        ))

    def update_workout_name(self) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        new_name = self.ids.workout_name.text.strip()
        old_name = app.data_handler.edit_workout["workout_to_edit"]
        if old_name is not None:
            if new_name == '':
                app.message_handler.show_message(message="Empty workout name!", type="Error")
                self.ids.workout_name.text = old_name
            elif old_name == new_name:
                return
            else:
                app.data_handler.rename_workout(old_name, new_name)
                app.db_handler.rename_workout(old_name, new_name)
                app.data_handler.edit_workout["workout_to_edit"] = new_name
                app.message_handler.show_message(message=f"Saved workout: {new_name}", type="Success")
        else:
            existing_names = [workout["Workout"] for workout in app.data_handler.workouts["all_workouts"]]
            if new_name == '':
                app.message_handler.show_message(message="Empty workout name!", type="Error")
                self.ids.workout_name.text = ''
            elif new_name in existing_names:
                app.message_handler.show_message(message="Workout already exists!", type="Error")
            else:
                app.data_handler.add_workout({
                    "Workout": new_name,
                    "LastSession": ''
                })
                app.db_handler.add_workout(new_name)
                app.root.ids.screen_manager.get_screen("workouts").init_ui_values(app)
                app.data_handler.edit_workout["workout_to_edit"] = new_name
                app.message_handler.show_message(message=f"Saved workout: {new_name}", type="Success")


    def go_to_exercise_selection(self, exercise_to_replace: dict | None=None) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        app.data_handler.edit_workout["exercise_to_replace"] = exercise_to_replace
        app.data_handler.screen_manager["previous_screen_que"].append(self.name)
        app.root.ids.screen_manager.current = "addexercise"

    def add_or_replace_exercise(self, app, exercise: dict) -> None:
        for item in self.items:
            exercise_copy = item.exercise.copy()
            del exercise_copy["ExerciseID"]
            if exercise_copy == exercise:
                app.message_handler.show_message(message="Exercise Already In Workout", type="Error")
                return
        if app.data_handler.edit_workout["exercise_to_replace"] is None:
            self.add_exercise(app, exercise)
        else:
            self.replace_exercise(app, exercise)

    def add_exercise(self, app, exercise: dict) -> None:
        last_widget = self.ids.list_container.children[0]
        self.ids.list_container.remove_widget(last_widget)
        item = ExerciseListItem(
            exercise = exercise,
            on_replace_exercise = self.go_to_exercise_selection,
            on_delete_exercise = self.delete_exercise
        )
        self.ids.list_container.add_widget(item)
        self.ids.list_container.add_widget(last_widget)
        workout_contents = app.data_handler.edit_workout["workout_contents"]
        exercise["ExerciseID"] = len(workout_contents)
        workout_contents.append(exercise)
        app.data_handler.edit_workout["workout_contents"] = workout_contents
        workout_to_edit = app.data_handler.edit_workout["workout_to_edit"]
        if workout_to_edit is not None:
            app.db_handler.add_exercise_to_workout(workout_to_edit, exercise)
        self.init_ui_values(
            workout=workout_to_edit,
            exercises=workout_contents
        )
        app.message_handler.show_message(message="Added Exercise", type="Success")

    def replace_exercise(self, app, exercise: dict) -> None:
        workout_contents = app.data_handler.edit_workout["workout_contents"]
        old_exercise = app.data_handler.edit_workout["exercise_to_replace"]
        for i in range(len(workout_contents)):
            if workout_contents[i] == old_exercise:
                exercise["ExerciseID"] = old_exercise["ExerciseID"]
                workout_contents[i] = exercise
                break
        app.data_handler.edit_workout["workout_contents"] = workout_contents
        workout_to_edit = app.data_handler.edit_workout["workout_to_edit"]
        if workout_to_edit is not None:
            app.db_handler.replace_exercise_in_workout(workout_to_edit, old_exercise, exercise)
        self.init_ui_values(
            workout=workout_to_edit,
            exercises=workout_contents
        )
        app.message_handler.show_message(message="Replaced Exercise", type="Success")

    def delete_exercise(self, exercise: dict) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        for item in self.items:
            exercise_copy = item.exercise.copy()
            if exercise_copy == exercise:
                self.ids.list_container.remove_widget(item)
                self.items.remove(item)
                break
        workout_contents = app.data_handler.edit_workout["workout_contents"]
        workout_contents.remove(exercise)
        for i, d in enumerate(workout_contents, start=0):
            d["ExerciseID"] = i
        app.data_handler.edit_workout["workout_contents"] = workout_contents
        workout_to_edit = app.data_handler.edit_workout["workout_to_edit"]
        if workout_to_edit is not None:
            app.db_handler.delete_exercise_from_workout(workout_to_edit, exercise)
        self.init_ui_values(
            workout=workout_to_edit,
            exercises=workout_contents
        )
        app.message_handler.show_message(message="Removed Exercise", type="Success")
