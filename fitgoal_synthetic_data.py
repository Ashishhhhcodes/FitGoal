"""
FitGoal – Synthetic Dataset Generator
Seasons of Code 2026 | Checkpoint 1 Fallback
=============================================
Generates 1,000 rows of realistic workout/fitness data with all required input
features, plus intentional missing values and formatting inconsistencies for
the data-cleaning exercise in Checkpoint 2.

Usage:
    python fitgoal_synthetic_data.py
    # Outputs:  fitgoal_raw_dataset.csv
"""

import numpy as np
import pandas as pd
import random
import string

# ─────────────────────────────────────────────
# 1. Reproducibility
# ─────────────────────────────────────────────
SEED = 42
np.random.seed(SEED)
random.seed(SEED)

N = 1000  # number of rows

# ─────────────────────────────────────────────
# 2. Domain-level lookup tables
# ─────────────────────────────────────────────
EXERCISES = {
    "Chest":      ["Bench Press", "Push-Up", "Chest Fly", "Incline Press", "Cable Crossover"],
    "Back":       ["Pull-Up", "Bent-Over Row", "Lat Pulldown", "Deadlift", "Seated Row"],
    "Shoulders":  ["Overhead Press", "Lateral Raise", "Front Raise", "Arnold Press", "Face Pull"],
    "Legs":       ["Squat", "Leg Press", "Lunge", "Romanian Deadlift", "Calf Raise"],
    "Arms":       ["Bicep Curl", "Tricep Dip", "Hammer Curl", "Skull Crusher", "Preacher Curl"],
    "Core":       ["Plank", "Crunch", "Russian Twist", "Leg Raise", "Mountain Climber"],
    "Full Body":  ["Burpee", "Clean and Jerk", "Snatch", "Thruster", "Turkish Get-Up"],
    "Cardio":     ["Treadmill Run", "Rowing Machine", "Jump Rope", "Cycling", "Stair Climber"],
}

EQUIPMENT_MAP = {
    "Chest":      ["Barbell", "Dumbbells", "Bodyweight", "Cable Machine", "Smith Machine"],
    "Back":       ["Barbell", "Dumbbells", "Pull-Up Bar", "Cable Machine", "Resistance Bands"],
    "Shoulders":  ["Dumbbells", "Barbell", "Cable Machine", "Resistance Bands"],
    "Legs":       ["Barbell", "Dumbbells", "Leg Press Machine", "Bodyweight", "Smith Machine"],
    "Arms":       ["Dumbbells", "Barbell", "Cable Machine", "Resistance Bands", "EZ-Curl Bar"],
    "Core":       ["Bodyweight", "Mat", "Medicine Ball", "Pull-Up Bar", "Ab Wheel"],
    "Full Body":  ["Barbell", "Kettlebell", "Bodyweight", "Dumbbells"],
    "Cardio":     ["Treadmill", "Rowing Machine", "Jump Rope", "Stationary Bike", "None"],
}

DIFFICULTY_LEVELS = ["Beginner", "Intermediate", "Advanced"]
GOALS             = ["Weight Loss", "Muscle Gain", "Endurance", "Flexibility", "General Fitness"]
GENDER_VALUES     = ["Male", "Female", "Other"]
MUSCLE_GROUPS     = list(EXERCISES.keys())

# ─────────────────────────────────────────────
# 3. Build base records
# ─────────────────────────────────────────────
records = []
for _ in range(N):
    muscle_group = random.choice(MUSCLE_GROUPS)
    exercise     = random.choice(EXERCISES[muscle_group])
    equipment    = random.choice(EQUIPMENT_MAP[muscle_group])
    difficulty   = random.choice(DIFFICULTY_LEVELS)
    gender       = random.choice(GENDER_VALUES)
    goal         = random.choice(GOALS)

    # Realistic correlations: advanced users lift more weight, do more sets
    if difficulty == "Beginner":
        sets    = np.random.randint(2, 4)
        weight  = round(np.random.uniform(5, 40), 1)
    elif difficulty == "Intermediate":
        sets    = np.random.randint(3, 5)
        weight  = round(np.random.uniform(30, 100), 1)
    else:  # Advanced
        sets    = np.random.randint(4, 7)
        weight  = round(np.random.uniform(60, 200), 1)

    # Cardio: weight lifted is not applicable → set to 0
    if muscle_group == "Cardio":
        weight = 0.0
        sets   = 1

    # Reps per set
    reps_per_set = np.random.randint(5, 20)

    # Duration (minutes) – positively correlated with sets
    duration_min = int(sets * reps_per_set * np.random.uniform(0.3, 0.6) + np.random.randint(5, 20))

    # Body focus: which region the user wants to improve
    body_focus_options = [muscle_group, random.choice(MUSCLE_GROUPS)]
    body_focus = random.choice(body_focus_options)

    # Sleep (hours/night) – slightly higher for advanced athletes
    sleep_mean = 7.5 if difficulty == "Advanced" else 7.0
    sleep_hrs  = round(np.random.normal(sleep_mean, 0.8), 1)
    sleep_hrs  = max(4.0, min(10.0, sleep_hrs))

    # Nutrition (daily calories) – correlated with goal
    if goal == "Muscle Gain":
        calories = int(np.random.normal(2800, 300))
    elif goal == "Weight Loss":
        calories = int(np.random.normal(1800, 250))
    else:
        calories = int(np.random.normal(2200, 300))
    calories = max(1200, min(4500, calories))

    # Protein (g/day)
    protein_g = int(np.random.normal(150 if goal == "Muscle Gain" else 100, 25))
    protein_g = max(50, protein_g)

    # User age
    age = np.random.randint(16, 65)

    # BMI
    bmi = round(np.random.normal(24, 4), 1)
    bmi = max(16.0, min(40.0, bmi))

    # Experience (years)
    exp_years = {
        "Beginner": round(np.random.uniform(0, 1), 1),
        "Intermediate": round(np.random.uniform(1, 4), 1),
        "Advanced": round(np.random.uniform(4, 15), 1),
    }[difficulty]

    records.append({
        "exercise_name":   exercise,
        "muscle_group":    muscle_group,   # ← TARGET for classification tasks
        "body_focus":      body_focus,
        "difficulty_level": difficulty,
        "equipment":       equipment,
        "gender":          gender,
        "fitness_goal":    goal,
        "sets":            sets,
        "reps_per_set":    reps_per_set,
        "weight_kg":       weight,
        "duration_min":    duration_min,
        "sleep_hrs":       sleep_hrs,
        "daily_calories":  calories,
        "protein_g":       protein_g,
        "age":             age,
        "bmi":             bmi,
        "experience_yrs":  exp_years,
    })

df = pd.DataFrame(records)

# ─────────────────────────────────────────────
# 4. Inject realistic formatting issues
# ─────────────────────────────────────────────

# 4a. Mixed-case / typo variants for categorical columns
DIFFICULTY_TYPOS = [
    "beginner", "BEGINNER", "Beginer", "beginner ",
    "intermediate", "INTERMEDIATE", "Intermediat",
    "advanced", "ADVANCED", "Advancd",
]
for idx in df.sample(frac=0.08, random_state=1).index:
    df.at[idx, "difficulty_level"] = random.choice(DIFFICULTY_TYPOS)

GENDER_TYPOS = ["male", "MALE", "M", "female", "FEMALE", "F", "other", "OTHER"]
for idx in df.sample(frac=0.06, random_state=2).index:
    df.at[idx, "gender"] = random.choice(GENDER_TYPOS)

# 4b. Numeric columns stored as strings (e.g., "75.0 kg", "3 sets")
# Convert to object dtype first so mixed types are allowed
df["weight_kg"] = df["weight_kg"].astype(object)
df["sets"]      = df["sets"].astype(object)

for idx in df.sample(frac=0.04, random_state=3).index:
    df.at[idx, "weight_kg"] = str(df.at[idx, "weight_kg"]) + " kg"

for idx in df.sample(frac=0.03, random_state=4).index:
    df.at[idx, "sets"] = str(df.at[idx, "sets"]) + " sets"

# 4c. Out-of-range / sensor-error values
for idx in df.sample(frac=0.02, random_state=5).index:
    df.at[idx, "sleep_hrs"] = round(np.random.uniform(12, 24), 1)  # implausible sleep

for idx in df.sample(frac=0.01, random_state=6).index:
    df.at[idx, "bmi"] = -1  # sentinel for missing

# 4d. Duplicate rows (5 %): copy a random subset
n_dupes = int(N * 0.05)
dupe_rows = df.sample(n=n_dupes, random_state=7)
df = pd.concat([df, dupe_rows], ignore_index=True)

# 4e. Missing values (NaN) – simulate drop-outs per feature
missing_config = {
    "sleep_hrs":      0.06,
    "protein_g":      0.08,
    "daily_calories": 0.05,
    "bmi":            0.04,
    "experience_yrs": 0.07,
    "body_focus":     0.03,
    "equipment":      0.04,
    "weight_kg":      0.05,
}
for col, frac in missing_config.items():
    miss_idx = df.sample(frac=frac, random_state=hash(col) % 10000).index
    df.loc[miss_idx, col] = np.nan

# 4f. Shuffle final dataframe
df = df.sample(frac=1, random_state=99).reset_index(drop=True)

# ─────────────────────────────────────────────
# 5. Export
# ─────────────────────────────────────────────
OUTPUT_PATH = "fitgoal_raw_dataset.csv"
df.to_csv(OUTPUT_PATH, index=False)

# ─────────────────────────────────────────────
# 6. Quick quality report
# ─────────────────────────────────────────────
print("=" * 60)
print("  FitGoal – Synthetic Dataset Summary")
print("=" * 60)
print(f"  Total rows (incl. duplicates): {len(df)}")
print(f"  Columns : {df.shape[1]}")
print(f"  Saved to: {OUTPUT_PATH}\n")

print("── Column dtypes ──────────────────────────────────────────")
print(df.dtypes.to_string())

print("\n── Missing value counts ───────────────────────────────────")
missing = df.isnull().sum()
missing = missing[missing > 0]
print(missing.to_string())

print("\n── Target distribution (muscle_group) ─────────────────────")
print(df["muscle_group"].value_counts().to_string())

print("\n── Difficulty level sample (shows injected typos) ─────────")
print(df["difficulty_level"].value_counts().head(15).to_string())

print("\n── First 5 rows ───────────────────────────────────────────")
print(df.head().to_string(index=False))
print("=" * 60)
