import datetime
import time
from playsound import playsound
from tkinter import *
from threading import Thread

# Function to play alarm tone
def play_alarm_tone():
    playsound('alarm_tone.mp3')  # Replace with the path to your alarm tone

# Function to snooze the alarm
def snooze_alarm(current_alarm_time, snooze_minutes=5):
    snooze_time = current_alarm_time + datetime.timedelta(minutes=snooze_minutes)
    print(f"Snoozed! Next alarm at: {snooze_time.strftime('%H:%M:%S')}")
    return snooze_time

# Function to start the alarm
def start_alarm(alarm_time):
    while True:
        now = datetime.datetime.now()
        if now >= alarm_time:
            print("Alarm ringing!")
            play_alarm_tone()
            user_action = input("Press 's' to snooze or 'q' to quit: ").strip().lower()
            if user_action == 's':
                alarm_time = snooze_alarm(alarm_time)
            elif user_action == 'q':
                print("Alarm stopped.")
                break
        time.sleep(1)

# Function to set the alarm
def set_alarm():
    alarm_hour = int(alarm_hour_var.get())
    alarm_minute = int(alarm_minute_var.get())
    alarm_second = int(alarm_second_var.get())

    now = datetime.datetime.now()
    alarm_time = now.replace(hour=alarm_hour, minute=alarm_minute, second=alarm_second)
    if alarm_time < now:
        alarm_time += datetime.timedelta(days=1)  # Set for the next day if the time has passed

    print(f"Alarm set for: {alarm_time.strftime('%H:%M:%S')}")
    alarm_thread = Thread(target=start_alarm, args=(alarm_time,))
    alarm_thread.start()

# GUI Setup
root = Tk()
root.title("Clock with Alarm and Snooze")
root.geometry("400x300")

# Labels and Inputs
Label(root, text="Set Alarm Time (24-hour format):", font=("Helvetica", 14)).pack(pady=10)

frame = Frame(root)
frame.pack(pady=10)

alarm_hour_var = StringVar()
Entry(frame, textvariable=alarm_hour_var, width=5, font=("Helvetica", 14)).grid(row=0, column=0)
Label(frame, text=":", font=("Helvetica", 14)).grid(row=0, column=1)

alarm_minute_var = StringVar()
Entry(frame, textvariable=alarm_minute_var, width=5, font=("Helvetica", 14)).grid(row=0, column=2)
Label(frame, text=":", font=("Helvetica", 14)).grid(row=0, column=3)

alarm_second_var = StringVar()
Entry(frame, textvariable=alarm_second_var, width=5, font=("Helvetica", 14)).grid(row=0, column=4)

Button(root, text="Set Alarm", command=set_alarm, font=("Helvetica", 14), bg="green", fg="white").pack(pady=20)

# Start GUI
root.mainloop()
