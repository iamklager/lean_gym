Refactoring
- Move hard coded strings (e.g., messages, label texts, etc.) to constants file.
- Centralize widgets? Currently we have 3 versions of ExerciseListItem in ScrWorkout, ScrEditWorkout and ScrAddExercise.
- Combine current exercise screen and tab manager to one script.
- Clean up the adding, replacing and deleting of exercises, so that the entire screen does not have to be re-rendered everytime.

Behavior
- Add behavior to ExerciseListItems to only show the texts with values (e.g., only MDListItemHeadlineText).
- Enable app running in the backround (foregroundservice?).
- Close all existing popup messages if a new one is displayed.
- Chose last selection in PauseSound and ThemePalettePrimary if none is selected.
- Unhighlight list items after touching them.
- Enable back button functionality inside the file manager.
- Switch screens before background logic? (Dangerous if the app closes in the meantime but makes the experience smoother.)
- Make notifications appear on the top of the screen instead of the bottom?
- Reset the scroll of the exercise selection on enter.

Content
- Add weight unit setting.
- Color pop-up messages.
- Repeat sound and vibration at the end of the pause time until the user stops it before going back to the current exercise screen.
- Add language setting (only if there comes a day where anybody really uses this app).
- Change exercise selection to follow the tree-structure in the json-file (I.e., first you select the exercise, then specification 1, then specification 2, and so on.).
- Enable editing of tracked content.
- Add custom loading screen.
