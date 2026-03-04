import pyautogui
import time
import keyboard
import random
from datetime import datetime, timedelta

# ================= CONFIGURATION =================
# YOUR COORDINATES
COORD_CREATE_BUTTON = (3666, 213)
COORD_TITLE_FIELD   = (3314, 393)
COORD_SUBMIT_BUTTON = (3589, 1001)

# DATE SETTINGS
CURRENT_DATE_STR = "02-03-2026" # M-D-Y (February 3rd)
WEEKS_BACK = 3
WEEKEND_DAYS = [4, 5] # Friday & Saturday off

# TIME SETTINGS
WORK_START_TIME = "08:00" 
WORK_END_LIMIT  = "16:30" 

# POOL OF IT TASKS
IT_TASKS_POOL = [
    ("Printer Maintenance", "Resolved spooler errors and replaced maintenance kit."),
    ("Workstation Setup", "Cable management and hardware health check."),
    ("Password Resets", "Bulk password resets and MFA configuration."),
    ("Network Troubleshooting", "Investigated Wi-Fi dead zones and AP connectivity."),
    ("Handheld Scanner Fix", "Updated firmware and checked battery health on scanners."),
    ("Antivirus Audit", "Verified virus definitions on warehouse workstations."),
    ("Ticket Queue", "Cleared backlog of low priority support tickets."),
    ("Asset Inventory", "Cataloged new peripherals and updated tracker."),
    ("Email Support", "Fixed Outlook syncing issues for remote users."),
    ("VPN Connectivity", "Assisted sales team with VPN login errors.")
]

# ================= HELPER FUNCTIONS =================

def get_workdays_list(end_date_str, weeks_back):
    dates = []
    end_date = datetime.strptime(end_date_str, "%m-%d-%Y")
    start_date = end_date - timedelta(weeks=weeks_back)
    delta = end_date - start_date
    for i in range(delta.days + 1):
        day = start_date + timedelta(days=i)
        if day.weekday() not in WEEKEND_DAYS:
            # Output in M-D-Y format
            dates.append(day.strftime("%m-%d-%Y"))
    return dates

def get_am_pm_format(time_str):
    dt = datetime.strptime(time_str, "%H:%M")
    return dt.strftime("%I:%M"), dt.strftime("%p").lower()[0]

def add_minutes(time_str, minutes):
    dt = datetime.strptime(time_str, "%H:%M")
    dt = dt + timedelta(minutes=minutes)
    return dt.strftime("%H:%M")

def generate_daily_schedule():
    schedule = []
    current_time = WORK_START_TIME
    
    # Task 1: Cashvan (4 Hours)
    cashvan_end = add_minutes(current_time, 240)
    schedule.append({"title": "Cashvan Collection and Transections", "desc": "Daily collection and device syncing.", "start": current_time, "end": cashvan_end})
    current_time = cashvan_end
    
    target_end_dt = datetime.strptime(WORK_END_LIMIT, "%H:%M")
    while True:
        curr_dt = datetime.strptime(current_time, "%H:%M")
        if curr_dt >= target_end_dt: break
        remaining_mins = (target_end_dt - curr_dt).total_seconds() / 60
        duration = random.choice([30, 45, 60])
        if duration > remaining_mins: duration = int(remaining_mins)
        if duration <= 15: break
        
        task_info = random.choice(IT_TASKS_POOL)
        end_time = add_minutes(current_time, duration)
        schedule.append({"title": task_info[0], "desc": task_info[1], "start": current_time, "end": end_time})
        current_time = end_time
    return schedule

# ================= MAIN EXECUTION =================

def run_full_automation():
    workdays = get_workdays_list(CURRENT_DATE_STR, WEEKS_BACK)
    total_days = len(workdays)
    
    print(f"I found {total_days} days to process (M-D-Y format).")
    print("!!! STARTING IN 5 SECONDS !!! HOLD 'ESC' TO STOP !!!")
    time.sleep(5)

    for d_idx, date_str in enumerate(workdays, 1):
        daily_tasks = generate_daily_schedule()
        num_tasks = len(daily_tasks)
        
        for t_idx, task in enumerate(daily_tasks, 1):
            if keyboard.is_pressed('esc'):
                print("\nEmergency Stop triggered!")
                return

            s_hour, s_p = get_am_pm_format(task['start'])
            e_hour, e_p = get_am_pm_format(task['end'])

            # PROGRESS UPDATE
            print(f"Day {d_idx}/{total_days} | Task {t_idx}/{num_tasks} | {date_str} | {task['title']}", end='\r')

            # 1. Create Task
            pyautogui.click(COORD_CREATE_BUTTON)
            time.sleep(2.0)

            # 2. Title + Tap
            pyautogui.click(COORD_TITLE_FIELD)
            pyautogui.write(task['title'], interval=0.01)
            pyautogui.press('tab')

            # 3. Description + Tap
            pyautogui.write(task['desc'], interval=0.01)
            pyautogui.press('tab')

            # 4. Start Date (M-D-Y) + Tap
            pyautogui.write(date_str, interval=0.05)
            pyautogui.press('tab')

            # 5. Start Time + AM/PM + Double Tap
            pyautogui.write(s_hour, interval=0.05)
            pyautogui.write(s_p) 
            time.sleep(0.3)
            pyautogui.press('tab', presses=2)

            # 6. End Date (M-D-Y) + Tap
            pyautogui.write(date_str, interval=0.05)
            pyautogui.press('tab')

            # 7. End Time + AM/PM + Double Tap
            pyautogui.write(e_hour, interval=0.05)
            pyautogui.write(e_p) 
            time.sleep(0.3)
            pyautogui.press('tab', presses=2)

            # 8. Status (Down x2) + Tap
            pyautogui.press('down', presses=2)
            time.sleep(0.5)
            pyautogui.press('tab')

            # 9. Priority (Down x1) + Click Submit
            pyautogui.press('down')
            time.sleep(0.5)
            pyautogui.click(COORD_SUBMIT_BUTTON)

            # 10. Wait 2s and Press Enter
            time.sleep(2.5) # Slight extra buffer for network lag
            pyautogui.press('enter')
            
            # Final wait between tasks
            time.sleep(2.5) 

    print("\n\nSuccess! All tasks for 3 weeks have been entered in M-D-Y format.")

if __name__ == "__main__":
    pyautogui.FAILSAFE = True
    run_full_automation()