from kivy.lang.builder import Builder
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen

from .widgets import *


class ScrAddExercise(MDScreen):
    Builder.load_file("app/screens/add_exercise/add_exercise.kv")


    def back_button(self) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        self.reset_filter()
        go_to = app.data_handler.screen_manager["previous_screen_que"].pop()
        app.root.ids.screen_manager.current = go_to

    def on_enter(self, *args):
        app = MDApp.get_running_app()
        assert app is not None
        if app.root:
            app.data_handler.screen_manager["current_workout_tab_screen"] = self.name
        return super().on_enter(*args)

    def init_ui_values(self, app) -> None:
        all_exercises = app.db_handler.query_all_exercises()
        self.all_choices = []
        for e in all_exercises:
            search_keys = [e["Exercise"] ,e["Spec1"], e["Spec2"], e["Spec3"], e["Spec4"]]
            search_keys = [key.split() for key in search_keys]
            search_keys = [key for keys in search_keys for key in keys]
            search_keys = [key.lower() for key in search_keys if len(key) > 0]
            # All of this list text stuff needs updating across all lists...
            headline_text = self.get_headline_text(e["Exercise"], e["Spec1"])
            supporting_text = self.get_supporting_text(e["Spec2"], e["Spec3"])
            tertiary_text = self.get_tertiary_text(e["Spec4"])
            choice = {
                "exercise": e,
                "search_keys": search_keys,
                "headline_text": headline_text,
                "supporting_text": supporting_text,
                "tertiary_text": tertiary_text,
                "on_select_exercise": self.select_exercise
            }
            self.all_choices.append(choice)
        self.filtered_choices = self.all_choices
        self.populate_choices()

    def populate_choices(self) -> None:
        self.ids.exercise_list.data = [choice for choice in self.filtered_choices]

    def filter_choices(self, search_text: str) -> None:
        if search_text == '':
            if not self.all_choices == self.filtered_choices:
                self.filtered_choices = self.all_choices
                self.populate_choices()
            return
        search_text = search_text.lower()
        search_keys = search_text.split()
        self.filtered_choices = [
            choice for choice in self.all_choices
            if all(any(spec.startswith(prefix) for spec in choice["search_keys"]) for prefix in search_keys)
        ]
        self.populate_choices()

    def get_headline_text(self, exercise: str, spec1: str):
        pre = f"{spec1} " if len(spec1) > 0 else ''
        post = exercise
        text = f"{pre}{post}"
        return text if text != '' else ' '

    def get_supporting_text(self, spec2: str, spec3: str):
        pre = f"{spec2}: " if len(spec2) > 0 else ''
        post = spec3 if len(spec3) > 0 else ''
        text = f"{pre}{post}"
        return text if text != '' else ' '

    def get_tertiary_text(self, spec4: str):
        text = spec4 if len(spec4) > 0 else ''
        return text if text != '' else ' '

    def select_exercise(self, exercise: dict) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        current_workout = app.data_handler.workout["current_workout"]
        if current_workout is None:
            app.root.ids.screen_manager.get_screen("editworkout").add_or_replace_exercise(app, exercise)
        else:
            app.root.ids.screen_manager.get_screen("workout").add_or_replace_exercise(app, exercise)
        self.reset_filter()
        go_to = app.data_handler.screen_manager["previous_screen_que"].pop()
        app.root.ids.screen_manager.current = go_to

    def reset_filter(self) -> None:
        self.ids.exercise_search_text.text = ''
        self.filtered_choices = self.all_choices
