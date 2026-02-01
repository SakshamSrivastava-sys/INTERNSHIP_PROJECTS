#ALARM CLOCK
import time
from datetime import datetime
import winsound  

def set_alarm(alarm_time):
    print(f"Alarm is set for {alarm_time}.")
    while True:
        current_time = datetime.now().strftime("%H:%M:%S")
        if current_time == alarm_time:
            print("Wake up! It's time!")
            for _ in range(5):  
                winsound.Beep(1000, 500) 
                time.sleep(0.5)
            break
        time.sleep(1)

if __name__ == "__main__":
    print("Enter alarm time in HH:MM:SS format (24-hour clock):")
    alarm_time = input("Alarm time: ")
    try:
        datetime.strptime(alarm_time, "%H:%M:%S")  
        set_alarm(alarm_time)
    except ValueError:
        print("Invalid time format. Please use HH:MM:SS.")
