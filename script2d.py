import pyautogui
import time
import keyboard

# ================= CONFIGURATION =================
COORD_CREATE_BUTTON = (3666, 213)
COORD_TITLE_FIELD   = (3314, 393)
COORD_SUBMIT_BUTTON = (3589, 1001)

# TEST DATA
TEST_DATE = "03-02-2026" # Using D-M-Y as requested

def run_single_test():
    print("!!! FINAL WORKFLOW TEST: 1 TASK ONLY !!!")
    print("Starting in 5 seconds... Switch to your browser!")
    time.sleep(5)

    if keyboard.is_pressed('esc'): return

    # 1. Click on create my task
    pyautogui.click(COORD_CREATE_BUTTON)
    time.sleep(2.0)

    # 2. Click on title and type, then tap
    pyautogui.click(COORD_TITLE_FIELD)
    pyautogui.write("Cashvan Collection and Transections", interval=0.01)
    pyautogui.press('tab')

    # 3. Type description then tap
    pyautogui.write("Daily collection and device syncing.", interval=0.01)
    pyautogui.press('tab')

    # 4. Select start date (D-M-Y) then tap
    pyautogui.write(TEST_DATE, interval=0.05)
    pyautogui.press('tab')

    # 5. Select time + AM/PM then DOUBLE tap
    pyautogui.write("08:00", interval=0.05)
    pyautogui.write("a") # AM
    time.sleep(0.3)
    pyautogui.press('tab', presses=2) # DOUBLE TAP

    # 6. Select End date (D-M-Y) then tap
    pyautogui.write(TEST_DATE, interval=0.05)
    pyautogui.press('tab')

    # 7. Select time + AM/PM then DOUBLE tap
    pyautogui.write("12:00", interval=0.05)
    pyautogui.write("p") # PM
    time.sleep(0.3)
    pyautogui.press('tab', presses=2) # DOUBLE TAP

    # 8. Select status: Down arrow two times (Complete) then tap
    pyautogui.press('down', presses=2)
    time.sleep(0.5)
    pyautogui.press('tab')

    # 9. Select priority: Down arrow one time (Important) then click Submit
    pyautogui.press('down')
    time.sleep(0.5)
    pyautogui.click(COORD_SUBMIT_BUTTON)

    # 10. Wait 2 seconds and press Enter
    print("Submit clicked. Waiting 2 seconds...")
    time.sleep(2.0)
    pyautogui.press('enter')
    
    # Extra 2 seconds wait as per previous request to let page settle
    time.sleep(2.0)

    print("Test Complete.")

if __name__ == "__main__":
    pyautogui.FAILSAFE = True
    run_single_test()