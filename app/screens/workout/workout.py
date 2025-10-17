from kivy.lang.builder import Builder
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen

from ...settings.constants import N_LAST_DATES
from .widgets import *


class ScrWorkout(MDScreen):
    Builder.load_file("app/screens/workout/workout.kv")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.items = []

    def back_button(self) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        app.data_handler.clear_workout()
        app.data_handler.workouts["all_workouts"] = app.db_handler.query_all_workouts()
        app.root.ids.screen_manager.get_screen("workouts").init_ui_values(app)
        go_to = app.data_handler.screen_manager["previous_screen_que"].pop()
        app.root.ids.screen_manager.current = go_to

    def on_enter(self, *args):
        app = MDApp.get_running_app()
        assert app is not None
        if app.root:
            app.data_handler.screen_manager["current_workout_tab_screen"] = self.name
        return super().on_enter(*args)

    def init_ui_values(self, app) -> None:
        self.ids.list_container.clear_widgets()
        self.items = []
        body_weight_item = WorkoutBodyWeightListItem()
        body_weight_item.on_press = lambda: self.add_body_weight(app=app)
        self.ids.list_container.add_widget(body_weight_item)
        for exercise in app.data_handler.workout["workout_contents"]:
            item = WorkoutExerciseListItem(
                exercise = exercise,
                on_replace_exercise = self.go_to_exercise_selection
            )
            item.on_release = lambda ex=exercise: self.start_exercise(app=app, exercise=ex)
            self.ids.list_container.add_widget(item)
            self.items.append(item)
        self.ids.list_container.add_widget(
            WorkoutAddExerciseListItem(
                on_add_exercise=self.go_to_exercise_selection
            )
        )

    def add_body_weight(self, app) -> None:
        # Not elegant to render the bodyweight chart each time one goes to bodyweight, but this was
        # the "only" way I could get the x-axis to be formatted correctly, wihtout spending much
        # more time on a negligible performance increase.
        app.root.ids.screen_manager.get_screen("bodyweight").ids.history_chart.render_graph(app)
        app.data_handler.screen_manager["previous_screen_que"].append(self.name)
        app.root.ids.screen_manager.current = "bodyweight"

    def start_exercise(self, app, exercise: dict) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        app.data_handler.clear_current_exercise()
        app.data_handler.current_exercise["Exercise"] = exercise
        units = app.db_handler.query_exercise_units(exercise)
        app.data_handler.current_exercise["UnitIntensity"] = units["UnitIntensity"]
        app.data_handler.current_exercise["UnitVolume"] = units["UnitVolume"]
        date, time = app.data_handler.get_date_time()
        exercise_history = app.db_handler.query_exercise_history(exercise=exercise, n=N_LAST_DATES, date=date)
        app.data_handler.current_exercise["history"] = exercise_history
        current_sets = app.db_handler.query_current_exercise_sets(exercise=exercise, date=date)
        app.data_handler.current_exercise["current_sets"] = current_sets
        app.root.ids.screen_manager.get_screen("currentexercise").init_ui_values(app=app)
        app.data_handler.screen_manager["previous_screen_que"].append(self.name)
        app.root.ids.screen_manager.current = "currentexercise"

    def go_to_exercise_selection(self, exercise_to_replace: dict | None=None) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        app.data_handler.workout["exercise_to_replace"] = exercise_to_replace
        app.data_handler.screen_manager["previous_screen_que"].append(self.name)
        app.root.ids.screen_manager.current = "addexercise"

    def add_or_replace_exercise(self, app, exercise: dict) -> None:
        if app.data_handler.workout["exercise_to_replace"] is None:
            self.add_exercise(app, exercise)
        else:
            self.replace_exercise(app, exercise)
        self.init_ui_values(app)

    def add_exercise(self, app, exercise: dict) -> None:
        workout_contents = app.data_handler.workout["workout_contents"]
        if len(workout_contents) == 0:
            exercise["ExerciseID"] = 0
        else:
            exercise["ExerciseID"] = workout_contents[-1]["ExerciseID"] + 1
        app.data_handler.workout["workout_contents"].append(exercise)

    def replace_exercise(self, app, exercise: dict) -> None:
        for i in range(len(app.data_handler.workout["workout_contents"])):
            old_exercise = app.data_handler.workout["workout_contents"][i]
            if old_exercise == app.data_handler.workout["exercise_to_replace"]:
                exercise["ExerciseID"] = old_exercise["ExerciseID"]
                app.data_handler.workout["workout_contents"][i] = exercise
                break
