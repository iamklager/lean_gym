from kivy.lang.builder import Builder
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
import re

from ...settings.constants import N_LAST_DATES
from.widgets import *


class ScrBodyWeight(MDScreen):
    Builder.load_file("app/screens/body_weight/body_weight.kv")

    def back_button(self) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        go_to = app.data_handler.screen_manager["previous_screen_que"].pop()
        app.root.ids.screen_manager.current = go_to

    def on_enter(self, *args):
        app = MDApp.get_running_app()
        assert app is not None
        if app.root:
            app.data_handler.screen_manager["current_workout_tab_screen"] = self.name
        return super().on_enter(*args)

    def init_ui_values(self, app) -> None:
        self.ids.tabs.switch_tab(text=app.data_handler.body_weight["selected_tab"])
        weight_history = app.db_handler.query_body_weight_history(N_LAST_DATES)
        app.data_handler.body_weight["history"] = weight_history
        self.ids.history_table.ids.list_container.clear_widgets()
        for record in weight_history:
            self.ids.history_table.ids.list_container.add_widget(BodyWeightTableItem(
                body_weight=str(record["BodyWeight"]),
                date=record["Date"],
                time='' if record["Time"] is None else record["Time"]
            ))
            if record["Date"] == app.data_handler.today:
                app.data_handler.body_weight["current_body_weight"] = record
                self.ids.body_weight_text.text = str(record["BodyWeight"])

    def update_body_weight(self) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        old_weight = app.data_handler.body_weight["current_body_weight"]
        new_weight = self.ids.body_weight_text.text
        new_weight = new_weight.strip()
        if not self.validate_body_weight(new_weight):
            self.ids.body_weight_text.text = str(old_weight["BodyWeight"]) if old_weight is not None else ''
            app.message_handler.show_message(message="Weight Must Be A Positive Number!", type="Error")
        else:
            new_weight = float(new_weight)
            date, time = app.data_handler.get_date_time()
            self.ids.history_table.ids.list_container.add_widget(BodyWeightTableItem(
                body_weight=str(new_weight),
                date=date,
                time=time
            ))
            app.db_handler.add_body_weight(date, time, new_weight)
            app.data_handler.body_weight["current_body_weight"] = {
                "Date": date,
                "Time": time,
                "BodyWeight": new_weight
            }
            self.ids.history_chart.render_graph(app)
            app.message_handler.show_message(message="Tracked Body Weight!", type="Success")

    def validate_body_weight(self, body_weight: str) -> bool:
        pattern = re.compile(r"^(?:\d+\.\d+|\d+|\.\d+)$")
        return bool(pattern.match(body_weight))
