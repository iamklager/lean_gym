from datetime import datetime


class DataHandler():
    """
    Just an object to store and process all (state-)data outside of the db.
    For now it is structured following the existing screens. This is probably very stupid and I know it. But for now I'll leave it that way.
    """

    def __init__(self):
        self.clear_add_exercise()
        self.clear_body_weight()
        self.clear_current_exercise()
        self.clear_edit_workout()
        self.clear_pause()
        self.clear_screen_manager()
        self.clear_settings()
        self.clear_workout()
        self.clear_workouts()
        self.today = self.get_date_time()[0]

    def clear_add_exercise(self):
        self.add_exercise = {}

    def clear_body_weight(self):
        self.body_weight = {
            "current_body_weight": None,
            "history": [],
            "selected_tab": "Table"
        }

    def clear_current_exercise(self) -> None:
        self.current_exercise = {
            "Exercise": None,
            "history": [],
            "last_sets": [],
            "current_sets": []
        }

    def clear_edit_workout(self) -> None:
        self.edit_workout = {
            "workout_to_edit": None,
            "exercise_to_replace": None,
            "workout_contents" : []
        }

    def clear_pause(self) -> None:
        self.pause = {
            "start_pause": False
        }

    def clear_screen_manager(self) -> None:
        self.screen_manager = {
            "previous_screen_que": [],
            "came_from_settings": False,
            "current_workout_tab_screen": ""
        }

    def clear_settings(self) -> None:
        self.settings = {}

    def clear_workout(self) -> None:
        self.workout = {
            "current_workout": None,
            "workout_contents": None,
            "exercise_to_replace" : None
        }

    def clear_workouts(self) -> None:
        self.workouts = {
            "all_workouts": []
        }

    def add_workout(self, workout: str) -> None:
        self.workouts["all_workouts"].append(workout)

    def rename_workout(self, old_name: str, new_name: str) -> None:
        existing_names = [workout["Workout"] for workout in self.workouts["all_workouts"]]
        indx = existing_names.index(old_name)
        self.workouts["all_workouts"][indx]["Workout"] = new_name

    def delete_workout(self, workout: str) -> None:
        self.workouts["all_workouts"] = [
            old_workout for old_workout in self.workouts["all_workouts"]
            if old_workout["Workout"] != workout
        ]

    def get_date_time(self) -> tuple:
        # Not really sure if this belongs here
        timestamp = datetime.now()
        d = timestamp.strftime("%Y-%m-%d")
        t = timestamp.strftime("%H:%M:%S")
        return d, t

    def add_body_weight(self, new_weight: int | float, date: str, time: str) -> None:
        self.body_weight["current_body_weight"] = new_weight
        self.body_weight["history"].append({
            "Date": date,
            "Time": time,
            "BodyWeight": new_weight
        })
