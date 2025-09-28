from kivy.lang.builder import Builder
from kivy.properties import StringProperty
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout


class DarkMode(MDBoxLayout):
    Builder.load_file("app/screens/settings/widgets/dark_mode.kv")

    setting = StringProperty()

    def update_values(self, app) -> None:
        self.ids.switch.active = True if app.data_handler.settings[self.setting] == "Dark" else False
        app.root.ids.screen_manager.get_screen("bodyweight").ids.history_chart.render_graph(app)

    def confirm_selection(self) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        selected = "Dark" if self.ids.switch.active else "Light"
        app.theme_cls.theme_style = selected
        app.data_handler.settings[self.setting] = selected
        app.db_handler.update_setting(self.setting, selected)
        app.root.ids.screen_manager.get_screen("bodyweight").ids.history_chart.render_graph(app)
