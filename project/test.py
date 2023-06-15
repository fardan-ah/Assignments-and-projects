import tkinter as tk
from tkinter import messagebox

def add_workout():
    exercise = exercise_entry.get()
    sets = sets_entry.get()
    reps = reps_entry.get()

    # Code to add the workout to the data storage (e.g., CSV file or database)
    # ...

    messagebox.showinfo("Workout Added", "Workout added successfully.")

def set_goal():
    exercise = exercise_entry.get()
    goal = goal_entry.get()

    # Code to set a workout goal in the data storage
    # ...

    messagebox.showinfo("Goal Set", "Goal set successfully.")

def main():
    window = tk.Tk()
    window.title("Workout Tracker and Planner")

    # Exercise
    exercise_label = tk.Label(window, text="Exercise:")
    exercise_label.pack()
    exercise_entry = tk.Entry(window)
    exercise_entry.pack()

    # Sets
    sets_label = tk.Label(window, text="Sets:")
    sets_label.pack()
    sets_entry = tk.Entry(window)
    sets_entry.pack()

    # Reps
    reps_label = tk.Label(window, text="Reps:")
    reps_label.pack()
    reps_entry = tk.Entry(window)
    reps_entry.pack()

    # Add Workout Button
    add_workout_button = tk.Button(window, text="Add Workout", command=add_workout)
    add_workout_button.pack()

    # Goal
    goal_label = tk.Label(window, text="Goal:")
    goal_label.pack()
    goal_entry = tk.Entry(window)
    goal_entry.pack()

    # Set Goal Button
    set_goal_button = tk.Button(window, text="Set Goal", command=set_goal)
    set_goal_button.pack()

    window.mainloop()

if __name__ == '__main__':
    main()
