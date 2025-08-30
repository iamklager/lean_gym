from kivy.lang.builder import Builder
from kivy.properties import StringProperty
from kivymd.uix.boxlayout import MDBoxLayout


class ChoiceItem(MDBoxLayout):
    Builder.load_file("app/screens/settings/widgets/choice_item.kv")

    text = StringProperty()
    group = StringProperty()

    def __init__(self, **kwargs):
        self.on_select = kwargs.pop("on_select", None)
        super().__init__(**kwargs)

    def on_checked(self, checkbox, value):
        if value:
            self.parent_app.selected = self.text
            if self.on_select:
                self.on_select(self.text)
