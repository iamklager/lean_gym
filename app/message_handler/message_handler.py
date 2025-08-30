from kivy.metrics import dp
from kivymd.app import MDApp
from kivymd.uix.snackbar import (
    MDSnackbar, MDSnackbarText, MDSnackbarSupportingText,
    MDSnackbarButtonContainer, MDSnackbarCloseButton
)


class MessageHandler():
    """
    Kinda dumb to initialize a class with no arguments and only one method but I am too lazy to change it for now.
    """

    def show_message(self, message: str, type: str):
        message_box = MDSnackbar(
            MDSnackbarText(text=type),
            MDSnackbarSupportingText(text=message),
            orientation="horizontal",
            pos_hint={"center_x": .5},
            size_hint_x=0.9,
            y=dp(48)
        )
        close_button = MDSnackbarCloseButton(
            icon="close",
            on_press=lambda *args: message_box.dismiss()
        )
        message_box.add_widget(
            MDSnackbarButtonContainer(
                close_button,
                pos_hint={"center_y": 0.5}
            )
        )
        message_box.open()
