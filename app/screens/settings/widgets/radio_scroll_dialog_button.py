from kivy.lang.builder import Builder
from kivy.properties import StringProperty, ListProperty
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDButton, MDButtonText
from kivymd.uix.dialog import (
    MDDialog,
    MDDialogHeadlineText,
    MDDialogButtonContainer,
    MDDialogContentContainer,
)
from kivymd.uix.scrollview import MDScrollView

from .choice_item import ChoiceItem


class RadioScrollDialogButton(MDBoxLayout):
    Builder.load_file("app/screens/settings/widgets/radio_scroll_dialog_button.kv")

    setting = StringProperty()
    choices = ListProperty()
    label_text = StringProperty()
    dialog_title = StringProperty()


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.selected = None
        self.items = {}
        self.dialog_is_open = False

    def update_values(self, app) -> None:
        self.ids.settings_label.text = self.label_text
        self.selected = app.data_handler.settings[self.setting]
        self.ids.selection_button_text.text = self.selected
        self.create_dialog()

    def create_dialog(self) -> None:
        content_list = MDBoxLayout(
            orientation="vertical",
            spacing="6dp",
            size_hint_y=None,
            padding=("6dp", "6dp")
        )
        content_list.bind(minimum_height=content_list.setter("height"))
        for choice in self.choices:
            item = ChoiceItem(
                text=choice,
                group=self.setting,
                on_select=self.on_choice_selected
            )
            item.parent_app = self
            if choice == self.selected:
                item.ids.checkbox.active = True
            self.items[choice] = item
            content_list.add_widget(item)
        scroll_view = MDScrollView(
            id="scroll_view",
            size_hint_y=None,
            height="192dp"
            )
        scroll_view.add_widget(content_list)
        dialog_content = MDDialogContentContainer()
        dialog_content.add_widget(scroll_view)
        self.dialog = MDDialog(
            MDDialogHeadlineText(text=self.dialog_title),
            dialog_content,
            MDDialogButtonContainer(
                MDDialogButtonContainer(
                    MDButton(
                        MDButtonText(text="Cancel"),
                        style="text",
                        on_press=self.cancel_selection
                    )
                ),
                MDDialogButtonContainer(
                    MDButton(
                        MDButtonText(text="Ok"),
                        style="text",
                        on_press=self.confirm_selection
                    )
                )
            )
        )

    def show_dialog(self):
        self.dialog.open()
        self.dialog_is_open = True

    def on_choice_selected(self, selected) -> None:
        self.selected = selected
        app = MDApp.get_running_app()
        assert app is not None
        if self.setting == "ThemePalettePrimary":
            app.theme_cls.primary_palette = self.selected
        elif self.setting == "PauseSound":
            app.sound_handler.load_sound(self.selected)
            if self.dialog_is_open:
                app.sound_handler.play()


    def confirm_selection(self, *args) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        if app.data_handler.settings[self.setting] != self.selected:
            self.ids.selection_button_text.text = self.selected
            app.data_handler.settings[self.setting] = self.selected
            app.db_handler.update_setting(self.setting, self.selected)
        self.dialog.dismiss()
        self.dialog_is_open = False

    def cancel_selection(self, *args) -> None:
        app = MDApp.get_running_app()
        assert app is not None
        if app.data_handler.settings[self.setting] != self.selected:
            self.selected = app.data_handler.settings[self.setting]
            if self.setting == "ThemePalettePrimary":
                app.theme_cls.primary_palette = self.selected
            elif self.setting == "PauseSound":
                app.sound_handler.load_sound(self.selected)
            self.select_item(self.selected)
        self.dialog.dismiss()
        self.dialog_is_open = False

    def select_item(self, item) -> None:
        self.items[item].ids.checkbox.active = True
