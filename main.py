 import webbrowser
import time
import datetime

# --- Configuration ---
# Schedule format: 'HH:MM': ('Name of the Task', 'URL to open')
SCHEDULE = {
    '05:50': ('Subh ka Manglacharan', 'https://youtu.be/wqlb4C68xOI'),
    '06:00': ('Nityaniyam', 'https://youtu.be/PioAYDK880A'),
    '12:00': ('Asur Nikandan Ramaini', 'https://youtu.be/_gm-NcYHCls'),
    '18:00': ('Sandhya Aarti', 'https://youtu.be/F0VPL-SWHUE'),
    '19:30': ('Satsang Time', 'https://youtube.com/@saintrampaljimaharaj')
}

# --- Automation Logic ---

def run_scheduler():
    """
    Main function to run the scheduler loop.
    Checks the time every second and opens URLs based on the schedule.
    """
    executed_tasks_today = set()
    print("🙏 Sadhana Automation Script Started 🙏")
    print("Running in the background. It will open content at scheduled times.")
    print("Press Ctrl+C to stop the script.")

    try:
        while True:
            now = datetime.datetime.now()
            current_time_str = now.strftime('%H:%M')
            
            # Reset the list of executed tasks at the beginning of a new day (midnight)
            if current_time_str == '00:00' and '00:00' not in executed_tasks_today:
                print(f"[{now.strftime('%Y-%m-%d %H:%M:%S')}] New day! Resetting all tasks.")
                executed_tasks_today.clear()
                # Add a marker to ensure it only resets once per day
                executed_tasks_today.add('00:00')

            # Check if the current time matches a scheduled task
            if current_time_str in SCHEDULE and current_time_str not in executed_tasks_today:
                task_name, url = SCHEDULE[current_time_str]
                
                print(f"[{now.strftime('%Y-%m-%d %H:%M:%S')}] It's {current_time_str}. Opening '{task_name}'...")
                
                # Open the URL in a new tab of the default browser
                webbrowser.open(url, new=2)
                
                # Mark this task as done for today to prevent it from re-opening
                executed_tasks_today.add(current_time_str)
                print(f"'{task_name}' has been opened. Next check in a minute.")
                
                # Sleep for 60 seconds to avoid checking again in the same minute
                time.sleep(60) 
            else:
                # Wait for 1 second before checking the time again
                time.sleep(1)

    except KeyboardInterrupt:
        print("\nScript stopped by user. Sat Saheb!")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    run_scheduler()
