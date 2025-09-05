Refactoring
- Move hard coded strings (e.g., messages, label texts, etc.) to constants file.
- Centralize widgets? Currently we have 3 versions of ExerciseListItem in ScrWorkout, ScrEditWorkout and ScrAddExercise.
- Combine current exercise screen and tab manager to one script.

Behavior
- Add behavior to ExerciseListItems to only show the texts with values (e.g., only MDListItemHeadlineText).
- Either fix using the back button to go back from settings or remove all things related to it.
- Enable app running in the backround (foregroundservice?).
- Make keyboard not overlap the app but rather move it away.
- Close all existing popup messages if a new one is displayed.
- Chose last selection in PauseSound and ThemePalettePrimary if none is selected.
- Round intensity and volume if the are integers.
- Fix data import not resetting screens correctly.
- Unhighlight list items after touching them.

Content
- Add charts.
- Add weight unit setting.
- Color pop-up messages.
- Repeat sound and vibration at the end of the pause time until the user stops it before going back to the current exercise screen.
- Add language setting (only if there comes a day where anybody really uses this app).
- Change exercise selection to follow the tree-structure in the json-file (I.e., first you select the exercise, then specification 1, then specification 2, and so on.).
