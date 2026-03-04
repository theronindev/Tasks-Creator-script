import customtkinter as ctk
import pyautogui
import json
import os
import threading
import keyboard
import time
import webbrowser
from PIL import Image
from datetime import datetime, timedelta
from tkcalendar import DateEntry

# --- Theme Configuration ---
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class TasksAutomation(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Tasks Automation")
        self.geometry("500x550")
        self.resizable(False, False)
        
        self.settings_file = "app_settings.json"
        self.coords = self.load_settings()
        self.is_running = False

        self.setup_ui()

    def setup_ui(self):
        # 1. Header & Warning
        self.header = ctk.CTkLabel(self, text="TASKS AUTOMATION SYSTEM", font=("Segoe UI", 18, "bold"))
        self.header.pack(pady=(10, 0))
        
        self.esc_label = ctk.CTkLabel(self, text="HOLD 'ESC' TO STOP THE SCRIPT AT ANY TIME", 
                                      font=("Segoe UI", 11, "bold"), text_color="orange")
        self.esc_label.pack(pady=(0, 10))

        # 2. Input Section
        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.pack(padx=20, pady=5, fill="both", expand=True)

        self.title_lbl = ctk.CTkLabel(self.main_frame, text="Titles (One per line):")
        self.title_lbl.grid(row=0, column=0, padx=10, pady=2, sticky="w")
        self.title_text = ctk.CTkTextbox(self.main_frame, height=80, width=210)
        self.title_text.grid(row=1, column=0, padx=10, pady=5)

        self.desc_lbl = ctk.CTkLabel(self.main_frame, text="Descriptions (One per line):")
        self.desc_lbl.grid(row=0, column=1, padx=10, pady=2, sticky="w")
        self.desc_text = ctk.CTkTextbox(self.main_frame, height=80, width=210)
        self.desc_text.grid(row=1, column=1, padx=10, pady=5)

        # 3. Date & Console
        self.mid_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.mid_frame.grid(row=2, column=0, columnspan=2, pady=10)

        self.start_cal = DateEntry(self.mid_frame, width=12, date_pattern='mm-dd-yyyy')
        self.start_cal.pack(side="left", padx=20)
        self.end_cal = DateEntry(self.mid_frame, width=12, date_pattern='mm-dd-yyyy')
        self.end_cal.pack(side="left", padx=20)

        self.status_box = ctk.CTkTextbox(self.main_frame, height=60, fg_color="#1a1a1a", text_color="#00FF00")
        self.status_box.grid(row=3, column=0, columnspan=2, padx=10, pady=5, sticky="ew")
        self.log("System Ready...")

        # 4. Progress
        self.progress_bar = ctk.CTkProgressBar(self, width=440, height=20)
        self.progress_bar.set(0)
        self.progress_bar.pack(pady=10)
        self.pct_label = ctk.CTkLabel(self.progress_bar, text="0%", font=("Segoe UI", 12, "bold"), text_color="white", fg_color="transparent")
        self.pct_label.place(relx=0.5, rely=0.5, anchor="center")

        # 5. Buttons
        self.btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.btn_frame.pack(pady=5)
        self.btn_setup = ctk.CTkButton(self.btn_frame, text="Setup Coords", width=150, command=self.start_setup_mode)
        self.btn_setup.grid(row=0, column=0, padx=10)
        self.btn_run = ctk.CTkButton(self.btn_frame, text="Run Automation", width=150, fg_color="green", command=self.start_automation)
        self.btn_run.grid(row=0, column=1, padx=10)

        # 6. Credit
        self.credit_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.credit_frame.pack(side="bottom", pady=5)
        self.credit_btn = ctk.CTkButton(self.credit_frame, text="Developed by: The Ronin Dev", fg_color="transparent", 
                                        text_color="#3498db", font=("Segoe UI", 10), command=lambda: webbrowser.open("https://github.com/theronindev"))
        self.credit_btn.pack(side="left")

    def log(self, msg):
        self.status_box.delete("0.0", "end")
        self.status_box.insert("0.0", f">> {msg}")

    def load_settings(self):
        if os.path.exists(self.settings_file):
            with open(self.settings_file, "r") as f: return json.load(f)
        return None

    def start_setup_mode(self):
        threading.Thread(target=self.capture_coordinates, daemon=True).start()

    def capture_coordinates(self):
        new_coords = {}
        targets = [("create_btn", "Create Button"), ("title_field", "Title Box"), ("submit_btn", "Submit Button")]
        for key, name in targets:
            self.log(f"Hover {name} and press 'S'...")
            while not keyboard.is_pressed('s'): time.sleep(0.1)
            pos = pyautogui.position()
            new_coords[key] = (pos.x, pos.y)
            time.sleep(1)
        with open(self.settings_file, "w") as f: json.dump(new_coords, f)
        self.coords = new_coords
        self.log("Coordinates Saved!")

    def start_automation(self):
        titles = self.title_text.get("0.0", "end").strip().split('\n')
        descs = self.desc_text.get("0.0", "end").strip().split('\n')
        
        if not self.coords:
            self.log("ERROR: Set coordinates first!")
            return
        if not titles or not descs or titles[0] == "":
            self.log("ERROR: Inputs are empty!")
            return

        self.is_running = True
        threading.Thread(target=self.automation_loop, args=(titles, descs), daemon=True).start()

    def automation_loop(self, titles, descs):
        try:
            start_date = self.start_cal.get_date()
            end_date = self.end_cal.get_date()
            workdays = []
            curr = start_date
            while curr <= end_date:
                if curr.weekday() not in [4, 5]: workdays.append(curr.strftime("%m-%d-%Y"))
                curr += timedelta(days=1)

            total_entries = len(workdays) * len(titles)
            count = 0

            self.log("STARTING IN 5 SECONDS... OPEN YOUR BROWSER!")
            time.sleep(5)

            for date_val in workdays:
                for i in range(len(titles)):
                    if keyboard.is_pressed('esc'):
                        self.log("STOPPED BY USER")
                        return

                    self.log(f"Running: {titles[i]} ({date_val})")
                    
                    # --- REAL 11-STEP WORKFLOW START ---
                    # 1. Create
                    pyautogui.click(self.coords['create_btn'])
                    time.sleep(2)
                    
                    # 2 & 3. Title/Desc
                    pyautogui.click(self.coords['title_field'])
                    pyautogui.write(titles[i], interval=0.01)
                    pyautogui.press('tab')
                    pyautogui.write(descs[i], interval=0.01)
                    pyautogui.press('tab')
                    
                    # 4 & 5. Date/Time Start
                    pyautogui.write(date_val, interval=0.02)
                    pyautogui.press('tab')
                    pyautogui.write("08:00")
                    pyautogui.write("a")
                    pyautogui.press('tab', presses=2)
                    
                    # 6 & 7. Date/Time End
                    pyautogui.write(date_val, interval=0.02)
                    pyautogui.press('tab')
                    pyautogui.write("04:30")
                    pyautogui.write("p")
                    pyautogui.press('tab', presses=2)
                    
                    # 8. Status (Down x2)
                    pyautogui.press('down', presses=2)
                    pyautogui.press('tab')
                    
                    # 9. Priority (Down x1)
                    pyautogui.press('down')
                    pyautogui.click(self.coords['submit_btn'])
                    
                    # 10 & 11. Wait and Enter
                    time.sleep(2)
                    pyautogui.press('enter')
                    time.sleep(2.5)
                    # --- WORKFLOW END ---

                    count += 1
                    percent = count / total_entries
                    self.progress_bar.set(percent)
                    self.pct_label.configure(text=f"{int(percent*100)}%")

            self.log("ALL TASKS COMPLETED!")
        except Exception as e:
            self.log(f"ERROR: {str(e)[:25]}...")
        finally:
            self.is_running = False

if __name__ == "__main__":
    app = TasksAutomation()
    app.mainloop()