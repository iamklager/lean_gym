import sqlite3
from pathlib import Path
import json
import os

from ..settings.constants import (
    DEFAULT_THEME_STYLE, DEFAULT_THEME_PALETTE_PRIMARY, DEFAULT_PAUSE_TIME, DEFAULT_PAUSE_VIBRATION,
    DEFAULT_PAUSE_SOUND
)

class DBHandler():
    def __init__(self, db_path: str) -> None:
        self.db_path = db_path
        self._initialize_database()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _initialize_database(self) -> None:
        file_path = Path(self.db_path)
        if not file_path.is_file():
            self._create_database()
            self._fill_exercises_from_json()
            self._fill_settings()

    def _create_database(self) -> None:
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS exercises (
                    Exercise TEXT NOT NULL,
                    Spec1 TEXT NOT NULL,
                    Spec2 TEXT NOT NULL,
                    Spec3 TEXT NOT NULL,
                    Spec4 TEXT NOT NULL,
                    UnitIntensity TEXT NOT NULL,
                    UnitVolume TEXT NOT NULL,
                    PRIMARY KEY (Exercise, Spec1, Spec2, Spec3, Spec4)
                );
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS workouts (
                    Workout TEXT NOT NULL PRIMARY KEY,
                    LastSession TEXT NOT NULL
                );
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS workout_contents (
                    Workout TEXT NOT NULL,
                    ExerciseID INTEGER NOT NULL,
                    Exercise TEXT NOT NULL,
                    Spec1 TEXT NOT NULL,
                    Spec2 TEXT NOT NULL,
                    Spec3 TEXT NOT NULL,
                    Spec4 TEXT NOT NULL,
                    PRIMARY KEY (Workout, Exercise, Spec1, Spec2, Spec3, Spec4)
                    FOREIGN KEY (Workout)
                    REFERENCES workouts (Workout) ON UPDATE CASCADE,
                    FOREIGN KEY (Exercise, Spec1, Spec2, Spec3, Spec4)
                    REFERENCES exercises (Exercise, Spec1, Spec2, Spec3, Spec4) ON UPDATE CASCADE
                );
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS workout_history (
                    Date TEXT NOT NULL,
                    Time TEXT,
                    Workout TEXT NOT NULL,
                    ExerciseNumber INTEGER NOT NULL,
                    Exercise TEXT NOT NULL,
                    Spec1 TEXT NOT NULL,
                    Spec2 TEXT NOT NULL,
                    Spec3 TEXT NOT NULL,
                    Spec4 TEXT NOT NULL,
                    Intensity REAL NOT NULL,
                    Volume REAL NOT NULL,
                    PRIMARY KEY (Workout, Date, ExerciseNumber),
                    FOREIGN KEY (Exercise, Spec1, Spec2, Spec3, Spec4)
                    REFERENCES exercises (Exercise, Spec1, Spec2, Spec3, Spec4) ON UPDATE CASCADE
                );
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS weight_history (
                    [Date] TEXT NOT NULL,
                    [Time] TEXT NOT NULL,
                    BodyWeight REAL NOT NULL
                );
            """)
            cursor.execute("""
                CREATE UNIQUE INDEX idx_weight_history
                ON weight_history ([Date], [Time]);
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS settings (
                    ThemeStyle TEXT NOT NULL,
                    ThemePalettePrimary TEXT NOT NULL,
                    PauseTime INTEGER NOT NULL,
                    PauseVibration INTEGER NOT NULL,
                    PauseSound TEXT NOT NULL
                );
            """)

    def _fill_exercises_from_json(self) -> None:
        """
        This seems so utterly retarded but it works and is done only once so I'll just leave it as is.
        Of course this could be done somewhat fancier but I'll get to it should the exercises.json format change.
        """
        with open(os.path.abspath("app/settings/exercises.json"), 'r') as json_file:
            e_dct = json.load(json_file)
        exercises = e_dct.keys()
        for exercise in exercises:
            units_intensity = e_dct[exercise]["Units"]["Intensity"]
            units_volume = e_dct[exercise]["Units"]["Volume"]
            if not e_dct[exercise]["Specifications"]:
                self._add_exercise_specs(exercise, '', '', '', '', units_intensity, units_volume)
                continue
            specs1 = e_dct[exercise]["Specifications"].keys()
            for spec1 in specs1:
                if not e_dct[exercise]["Specifications"][spec1]:
                    self._add_exercise_specs(exercise, spec1, '', '', '', units_intensity, units_volume)
                    continue
                specs2 = e_dct[exercise]["Specifications"][spec1].keys()
                for spec2 in specs2:
                    if not e_dct[exercise]["Specifications"][spec1][spec2]:
                        self._add_exercise_specs(exercise, spec1, spec2, '', '', units_intensity, units_volume)
                        continue
                    specs3 = e_dct[exercise]["Specifications"][spec1][spec2].keys()
                    for spec3 in specs3:
                        if not e_dct[exercise]["Specifications"][spec1][spec2][spec3]:
                            self._add_exercise_specs(exercise, spec1, spec2, spec3, '', units_intensity, units_volume)
                            continue
                        specs4 = e_dct[exercise]["Specifications"][spec1][spec2][spec3]
                        for spec4 in specs4:
                            self._add_exercise_specs(exercise, spec1, spec2, spec3, spec4, units_intensity, units_volume)

    def _add_exercise_specs(
        self, exercise: str, spec1: str, spec2: str, spec3: str, spec4: str, units_intensity: str, units_volume: str
    ) -> None:
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO exercises
                (Exercise, Spec1, Spec2, Spec3, Spec4, UnitIntensity, UnitVolume)
                VALUES (?, ?, ?, ?, ?, ?, ?);
                """,
                (exercise, spec1, spec2, spec3, spec4, units_intensity, units_volume)
            )

    def _fill_settings(self) -> None:
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO settings
                (ThemeStyle, ThemePalettePrimary, PauseTime, PauseVibration, PauseSound)
                VALUES (?, ?, ?, ?, ?);
                """,
                (
                    DEFAULT_THEME_STYLE, DEFAULT_THEME_PALETTE_PRIMARY, DEFAULT_PAUSE_TIME, DEFAULT_PAUSE_VIBRATION,
                    DEFAULT_PAUSE_SOUND
                )
            )

    def query_setting(self, setting) -> str | int:
        """
        I don't think this will ever be called.
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT ? FROM settings;",
                (setting,)
            )
            res = cursor.fetchone()
        return res

    def query_all_settings(self) -> dict:
        with self._connect() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM settings;")
            res = cursor.fetchone()
            res = dict(res)
        return res

    def update_setting(self, setting, value) -> None:
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                f"""
                UPDATE settings set {setting} = ?;
                """,
                (value,)
            )

    def query_all_workouts(self) -> list:
        with self._connect() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("""
                SELECT *
                FROM workouts
                ORDER BY LastSession DESC;
            """)
            rows = cursor.fetchall()
            res = [dict(row) for row in rows]
        return res

    def query_workout_contents(self, workout) -> list:
        with self._connect() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT ExerciseID, Exercise, Spec1, Spec2, Spec3, Spec4
                FROM workout_contents
                WHERE Workout == ?
                ORDER BY ExerciseID ASC;
                """,
                (workout,)
            )
            rows = cursor.fetchall()
            res = [dict(row) for row in rows]
        return res

    def query_all_exercises(self):
        with self._connect() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("""
                SELECT Exercise, Spec1, Spec2, Spec3, Spec4
                FROM exercises;
            """)
            rows = cursor.fetchall()
            res = [dict(row) for row in rows]
        return res

    def delete_workout(self, workout) -> None:
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "DELETE FROM workouts WHERE Workout = ?",
                (workout,)
            )
            cursor.execute(
                "DELETE FROM workout_contents WHERE Workout = ?",
                (workout,)
            )

    def delete_exercise_from_workout(self, workout: str, exercise: dict) -> None:
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                DELETE FROM workout_contents
                WHERE Workout = ?
                    AND Exercise = ?
                    AND Spec1 = ?
                    AND Spec2 = ?
                    AND Spec3 = ?
                    And Spec4 = ?;
                """,
                (
                    workout, exercise["Exercise"], exercise["Spec1"],
                    exercise["Spec2"], exercise["Spec3"], exercise["Spec4"]
                )
            )
            cursor.execute(
                """
                WITH ranked AS (
                    SELECT rowid, ROW_NUMBER() OVER (ORDER BY ExerciseID) - 1 AS NewID
                    FROM workout_contents
                    WHERE Workout = ?
                )
                UPDATE workout_contents
                SET ExerciseID = (SELECT NewID FROM ranked WHERE ranked.rowid = workout_contents.rowid)
                WHERE Workout = ?;
                """,
                (workout, workout)
            )

    def add_workout(self, workout: str) -> None:
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO Workouts (Workout, LastSession)
                VALUES (?, '');
                """,
                (workout,)
            )

    def add_exercise_to_workout(self, workout: str, exercise: dict) -> None:
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO workout_contents
                (Workout, ExerciseID, Exercise, Spec1, Spec2, Spec3, Spec4)
                VALUES (
                    ?,
                    (
                        SELECT CASE
                            WHEN MAX(ExerciseID) IS NULL THEN 0
                            ELSE MAX(ExerciseID) + 1
                        END
                        FROM workout_contents
                        WHERE Workout = ?
                    ),
                    ?, ?, ?, ?, ?
                )
                """,
                (
                    workout, workout, exercise["Exercise"], exercise["Spec1"],
                    exercise["Spec2"], exercise["Spec3"], exercise["Spec4"]
                )
            )

    def replace_exercise_in_workout(self, workout: str, old: dict, new: dict) -> None:
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                UPDATE workout_contents
                SET
                    Exercise = ?,
                    Spec1 = ?,
                    Spec2 = ?,
                    Spec3 = ?,
                    Spec4 = ?
                WHERE workout = ?
                    AND Exercise = ?
                    AND Spec1 = ?
                    AND Spec2 = ?
                    AND Spec3 = ?
                    AND Spec4 = ?;
                """,
                (
                    new["Exercise"], new["Spec1"], new["Spec2"],
                    new["Spec3"], new["Spec4"],
                    workout, old["Exercise"], old["Spec1"],
                    old["Spec2"], old["Spec3"], old["Spec4"]
                )
            )

    def rename_workout(self, old_name: str, new_name: str) -> None:
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                UPDATE workouts
                SET Workout = ?
                WHERE Workout = ?;
                """,
                (new_name, old_name)
            )
            cursor.execute(
                """
                UPDATE workout_contents
                SET Workout = ?
                WHERE Workout = ?;
                """,
                (new_name, old_name)
            )
            cursor.execute(
                """
                UPDATE workout_history
                SET Workout = ?
                WHERE Workout = ?;
                """,
                (new_name, old_name)
            )

    def add_body_weight(self, date: str, time: str, body_weight: int | float) -> None:
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO weight_history ([Date], [Time], BodyWeight)
                VALUES (?, ?, ?)
                ON CONFLICT([Date], [Time])
                DO UPDATE SET BodyWeight = excluded.BodyWeight;
                """,
                (date, time, body_weight)
            )

    def query_body_weight_history(self, n: int) -> None:
        with self._connect() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(
                """
                WITH last_n AS (
                    SELECT DISTINCT Date
                    FROM weight_history
                    ORDER BY Date DESC
                    LIMIT ?
                )
                SELECT *
                FROM weight_history
                WHERE Date >= (
                    SELECT Date
                    FROM last_n
                    ORDER BY Date ASC
                    LIMIT 1
                )
                ORDER BY Date, Time ASC;
                """,
                (n, )
            )
            rows = cursor.fetchall()
            res = [dict(row) for row in rows]
        return res

    def query_exercise_units(self, exericse: dict) -> None:
        with self._connect() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT UnitIntensity, UnitVolume
                FROM exercises
                WHERE Exercise = ?
                    AND Spec1 = ?
                    AND Spec2 = ?
                    AND Spec3 = ?
                    AND Spec4 = ?;
                """,
                (exericse["Exercise"], exericse["Spec1"], exericse["Spec2"], exericse["Spec3"], exericse["Spec4"])
            )
            res = cursor.fetchone()
        res = dict(res)
        return res

    def add_set(
            self, workout: str, intensity: float | int, exercise: dict, volume: float | int, date: str, time: str
    ) -> None:
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO workout_history
                (Date, Time, Workout, ExerciseNumber, Exercise, Spec1, Spec2, Spec3, Spec4, Intensity, Volume)
                VALUES (
                    ?, ?, ?,
                    (
                        SELECT CASE
                            WHEN MAX(ExerciseNumber) IS NULL THEN 0
                            ELSE MAX(ExerciseNumber) + 1
                        END
                        FROM workout_history
                        WHERE workout = ?
                            AND Date = ?
                    ),
                    ?, ?, ?, ?, ?, ?, ?
                );
                """,
                (
                    date, time, workout, workout, date, exercise["Exercise"], exercise["Spec1"],
                    exercise["Spec2"], exercise["Spec3"], exercise["Spec4"], intensity, volume
                )
            )

    def query_exercise_history(self, exercise: dict, n: int, date: str) -> None:
        with self._connect() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(
                """
                WITH last_n AS (
                    SELECT DISTINCT Date
                    FROM workout_history
                    WHERE Exercise = ?
                        AND Spec1 = ?
                        AND Spec2 = ?
                        AND Spec3 = ?
                        AND Spec4 = ?
                    ORDER BY Date DESC
                    LIMIT ?
                )
                SELECT
                    Date,
                    Time,
                    Exercise,
                    Spec1,
                    Spec2,
                    Spec3,
                    Spec4,
                    Intensity,
                    Volume
                FROM workout_history
                WHERE Date >= (
                    SELECT Date
                    FROM last_n
                    ORDER BY Date ASC
                    LIMIT 1
                )
                    AND Date < ?
                    AND Exercise = ?
                    AND Spec1 = ?
                    AND Spec2 = ?
                    AND Spec3 = ?
                    AND Spec4 = ?
                ORDER BY Date ASC;
                """,
                (
                    exercise["Exercise"], exercise["Spec1"], exercise["Spec2"], exercise["Spec3"],
                    exercise["Spec4"], n, date, exercise["Exercise"], exercise["Spec1"],
                    exercise["Spec2"], exercise["Spec3"], exercise["Spec4"]
                )
            )
            rows = cursor.fetchall()
            res = [dict(row) for row in rows]
        return res

    def query_current_exercise_sets(self, exercise: dict, date: str) -> None:
        with self._connect() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT
                    Date,
                    Time,
                    Exercise,
                    Spec1,
                    Spec2,
                    Spec3,
                    Spec4,
                    Intensity,
                    Volume
                FROM workout_history
                WHERE Date IN (
                    SELECT DISTINCT Date
                    FROM workout_history
                    WHERE Date = ?
                    ORDER BY Date DESC
                )
                    AND Exercise = ?
                    AND Spec1 = ?
                    AND Spec2 = ?
                    AND Spec3 = ?
                    AND Spec4 = ?
                ORDER BY Date ASC;
                """,
                (
                    date, exercise["Exercise"], exercise["Spec1"],
                    exercise["Spec2"], exercise["Spec3"], exercise["Spec4"]
                )
            )
            rows = cursor.fetchall()
            res = [dict(row) for row in rows]
        return res

    def export_user_data(self) -> dict:
        tables = ["workouts", "workout_contents", "workout_history", "weight_history"]
        data = {}
        for table in tables:
            with self._connect() as conn:
                cursor = conn.execute(f"SELECT * FROM {table};")
                columns = [desc[0] for desc in cursor.description]
                rows = [dict(zip(columns, row)) for row in cursor.fetchall()]
                data[table] = rows
        return data

    def import_user_data(self, data: dict) -> None:
        with self._connect() as conn:
            conn.execute("BEGIN TRANSACTION")
            try:
                for table, rows in data.items():
                    conn.execute(f"DELETE FROM {table}")
                    for row in rows:
                        columns = list(row.keys())
                        placeholders = ','.join(['?' for _ in columns])
                        query = f"""
                            INSERT INTO {table} ({','.join(columns)})
                            VALUES ({placeholders})
                        """
                        conn.execute(query, list(row.values()))
                conn.execute("COMMIT")
            except Exception as e:
                conn.execute("ROLLBACK")
                raise e

    def update_last_session(self, workout: str, date: str) -> None:
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                UPDATE workouts
                SET LastSession = ?
                WHERE workout = ?
                """,
                (date, workout)
            )
