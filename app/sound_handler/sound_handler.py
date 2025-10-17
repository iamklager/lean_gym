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

            #print(f"Vibrator exists: {vibrator is not None}")
            from plyer import vibrator
            #print(f"Has Vibrator: {vibrator.hasVibrator()}")
            vibrator.vibrate(time=1)
            #print("vibrate done")

            #from jnius import autoclass
            ## Load the required classes
            #PythonActivity = autoclass('org.kivy.android.PythonActivity')
            #Context = autoclass('android.content.Context')
            #Vibrator = autoclass('android.os.Vibrator')
            #VibrationEffect = autoclass('android.os.VibrationEffect')
            #BuildVersion = autoclass('android.os.Build$VERSION')  # Corrected way to access Build.VERSION
            ## Get the vibrator system service
            #activity = PythonActivity.mActivity
            #vibrator = activity.getSystemService(Context.VIBRATOR_SERVICE)
            ## Check if vibrator is available
            #print("Vibrator exists:", vibrator is not None)
            #print("Vibrator is an instance of Vibrator:", isinstance(vibrator, Vibrator))
            ## Access the SDK version from Build$VERSION
            #try:
            #    sdk_int = BuildVersion.SDK_INT  # Access SDK_INT from Build$VERSION (correct)
            #    print(f"SDK Version: {sdk_int}")
            #    # Trigger vibration based on the SDK version
            #    if sdk_int >= 26:
                #        effect = VibrationEffect.createOneShot(500, VibrationEffect.DEFAULT_AMPLITUDE)
                #        vibrator.vibrate(effect)
            #    else:
                #        vibrator.vibrate(500)
                #    print("Vibration triggered.")
                #except Exception as e:
                    #    print("Vibration failed:", e)
