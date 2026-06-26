#!/usr/bin/env python3

import json
import sys
import yaml


def load_workout(filename):
    """Load the YAML workout description."""
    with open(filename, "r") as f:
        return yaml.safe_load(f)


def load_template(filename):
    """Load a Garmin JSON template."""
    with open(filename, "r") as f:
        return json.load(f)


def print_workout(workout):
    """Pretty-print the workout from the YAML file."""

    print("=" * 60)
    print(f"Workout: {workout['name']}")
    print("=" * 60)
    print()

    for exercise in workout["workout"]:

        print(exercise["exercise"])

        if "reps" in exercise:
            print(f"  Sets : {exercise['sets']}")
            print(f"  Reps : {exercise['reps']}")

        if "seconds" in exercise:
            print(f"  Sets : {exercise['sets']}")
            print(f"  Time : {exercise['seconds']} sec")

        print(f"  Rest : {exercise['rest']} sec")
        print()


def inspect_template(template):
    """Display basic information about the Garmin JSON."""

    print("=" * 60)
    print("Garmin Template")
    print("=" * 60)

    print("\nTop-level keys:\n")

    for key in template.keys():
        print(f"  {key}")

    print()

    segments = template.get("workoutSegments", [])

    print(f"Number of workout segments : {len(segments)}")

    if len(segments) > 0:

        steps = segments[0].get("workoutSteps", [])

        print(f"Number of steps           : {len(steps)}")

        print("\nStep summary:\n")

        for i, step in enumerate(steps):

            step_type = step.get("type", "UNKNOWN")

            print(f"{i+1:2d}. {step_type}")

            if "exerciseName" in step:
                print(f"      Exercise : {step['exerciseName']}")

            if "category" in step:
                print(f"      Category : {step['category']}")

            if "endConditionValue" in step:
                print(f"      End      : {step['endConditionValue']}")

            if "numberOfIterations" in step:
                print(f"      Repeat   : {step['numberOfIterations']}")

            print()


def main():

    if len(sys.argv) != 2:
        print("Usage:")
        print("    python3 garmin.py workouts/gym_a.yaml")
        sys.exit(1)

    workout = load_workout(sys.argv[1])

    print_workout(workout)

    template = load_template("templates/gym_a_template.json")

    inspect_template(template)


if __name__ == "__main__":
    main()
