from kivy.core.audio import SoundLoader
from kivy.utils import platform
from kivy import Config
Config.set('kivy', 'audio', 'ffpyplayer')

from ..settings.constants import PAUSE_SOUND_OPTIONS, VIBRATE_DURATION


class SoundHandler():
    def __init__(self, sound: str, vibrate_on: int):
        self.load_sound(sound)
        self.vibrate_on = vibrate_on

    def load_sound(self, sound) -> None:
        selection = PAUSE_SOUND_OPTIONS[sound]
        if selection is not None:
            self.sound = SoundLoader.load(f"app/settings/pause_sounds/{selection}")
        else:
            self.sound = None # I think this is redundant

    def play(self) -> None:
        if self.sound is not None:
            self.sound.play()

    def vibrate(self, duration_ms=VIBRATE_DURATION) -> None:
        if self.vibrate_on == 0:
            return
        elif platform == "linux":
            print(f"Vibrating {platform}")
            return
        elif platform == "android":
            print(f"Vibrating {platform}")
            from jnius import autoclass, cast

            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            activity = PythonActivity.mActivity
            Context = autoclass('android.content.Context')

            vibrator_service = activity.getSystemService(Context.VIBRATOR_SERVICE)
            vibrator = cast("android.os.Vibrator", vibrator_service)

            vibration_effect = autoclass("android.os.VibrationEffect")

            # first argument of createOneShot is the time in ms
            # second argument is the amplitude (range from 1 to 255), -1 is device standard amplitude
            vibrator.vibrate(vibration_effect.createOneShot(duration_ms, 255))
