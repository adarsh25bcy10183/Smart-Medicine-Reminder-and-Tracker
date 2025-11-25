import json
from datetime import datetime, date, timedelta

# --- Configuration ---
DATA_FILE = "tracker_data.json"
SCHEDULE_TIMES = ["08:00", "12:00", "20:00"] # Default times for Twice Daily meds

class MedicineTracker:
    def __init__(self):
        # Data Structure: Lists of Dictionaries
        self.medicines = []  # [{'id': 1, 'name': 'A', 'dosage': 'X mg', 'frequency': 'Twice Daily'}]
        self.intake_logs = [] # [{'med_id': 1, 'time_taken': '2025-11-25 08:15:00'}]
        self.load_data()

    def _get_next_id(self):
        """Helper to get the next sequential ID for a new medicine."""
        if not self.medicines:
            return 1
        return max(med['id'] for med in self.medicines) + 1
        
    def save_data(self):
        """Saves current state to the JSON file."""
        data = {
            'medicines': self.medicines,
            'intake_logs': self.intake_logs
        }
        with open(DATA_FILE, 'w') as f:
            json.dump(data, f, indent=4)
        print("💾 Data saved successfully.")

    def load_data(self):
        """Loads state from the JSON file."""
        try:
            with open(DATA_FILE, 'r') as f:
                data = json.load(f)
                self.medicines = data.get('medicines', [])
                self.intake_logs = data.get('intake_logs', [])
            print("🚀 Data loaded successfully.")
        except FileNotFoundError:
            print(f"⚠️ {DATA_FILE} not found. Starting with empty data.")
        except json.JSONDecodeError:
            print("❌ Error decoding JSON data. Starting with empty data.")

    # ------------------------------------
    # Core Feature 1: Add/View Medicine
    # ------------------------------------
    def add_medicine(self, name, dosage, frequency="Twice Daily"):
        """Adds a new medicine to the tracker."""
        new_id = self._get_next_id()
        self.medicines.append({
            'id': new_id,
            'name': name.strip(),
            'dosage': dosage.strip(),
            'frequency': frequency.strip()
        })
        print(f"✅ Medicine '{name}' added with ID: {new_id}")
        self.save_data()

    def display_medicines(self):
        """Prints the list of all tracked medicines."""
        if not self.medicines:
            print("No medicines tracked yet.")
            return
            
        print("\n--- 💊 Tracked Medicines ---")
        print("{:<5} {:<20} {:<10} {:<15}".format("ID", "NAME", "DOSAGE", "FREQUENCY"))
        print("-" * 50)
        for med in self.medicines:
            print("{:<5} {:<20} {:<10} {:<15}".format(
                med['id'], med['name'], med['dosage'], med['frequency']
            ))
        print("-" * 50)

    # ------------------------------------
    # Core Feature 2: Tracking and Logging
    # ------------------------------------
    def mark_as_taken(self, med_id):
        """Marks a medicine dose as taken for the current time."""
        med_id = int(med_id)
        
        # Find the medicine name
        med = next((m for m in self.medicines if m['id'] == med_id), None)
        if not med:
            print(f"❌ Error: Medicine with ID {med_id} not found.")
            return

        time_taken = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        self.intake_logs.append({
            'med_id': med_id,
            'time_taken': time_taken
        })
        print(f"✅ Dose for '{med['name']}' logged at {time_taken.split(' ')[1]}.")
        self.save_data()


    # ------------------------------------
    # Core Feature 3: Schedule and Report
    # ------------------------------------
    def view_today_schedule(self):
        """Generates and displays today's schedule with intake status."""
        today_date = date.today().strftime("%Y-%m-%d")
        print(f"\n--- 📅 Schedule for {today_date} ---")
        
        if not self.medicines:
            print("No medicines to schedule.")
            return
            
        is_schedule_empty = True
        
        for med in self.medicines:
            print(f"\n** {med['name']} ({med['dosage']}) **")
            
            # Use the defined schedule times for all medicines for simplicity
            for time_str in SCHEDULE_TIMES:
                is_schedule_empty = False
                
                # Create scheduled datetime for comparison (e.g., 2025-11-25 08:00:00)
                scheduled_dt_str = f"{today_date} {time_str}:00"
                scheduled_dt = datetime.strptime(scheduled_dt_str, "%Y-%m-%d %H:%M:%S")
                
                # Check for intake log within a window (e.g., 2 hours before/after)
                status = "❌ PENDING"
                log_time = "N/A"
                
                for log in self.intake_logs:
                    if log['med_id'] == med['id']:
                        log_dt = datetime.strptime(log['time_taken'], "%Y-%m-%d %H:%M:%S")
                        
                        # Only consider logs from today
                        if log_dt.date() == date.today():
                            # Check if the log is within 2 hours of the scheduled time
                            time_diff = abs(log_dt - scheduled_dt)
                            if time_diff <= timedelta(hours=2):
                                status = "✅ TAKEN"
                                log_time = log_dt.strftime("%H:%M")
                                break
                                
                print(f"  {time_str} - Status: {status} (Logged at: {log_time})")

        if is_schedule_empty:
             print("Please add medicines to see the schedule.")

    def generate_missed_report(self):
        """Generates a simple report of missed doses (only for today)."""
        today_date = date.today().strftime("%Y-%m-%d")
        now = datetime.now()
        
        print("\n--- 📉 Missed Doses Report (Today) ---")
        missed_count = 0
        
        for med in self.medicines:
            for time_str in SCHEDULE_TIMES:
                scheduled_dt_str = f"{today_date} {time_str}:00"
                scheduled_dt = datetime.strptime(scheduled_dt_str, "%Y-%m-%d %H:%M:%S")
                
                # 1. Check if the scheduled time has already passed
                if scheduled_dt < now:
                    
                    # 2. Check if a dose was logged within the window
                    was_taken = False
                    for log in self.intake_logs:
                        if log['med_id'] == med['id']:
                            log_dt = datetime.strptime(log['time_taken'], "%Y-%m-%d %H:%M:%S")
                            
                            if log_dt.date() == date.today():
                                time_diff = abs(log_dt - scheduled_dt)
                                if time_diff <= timedelta(hours=2):
                                    was_taken = True
                                    break

                    # 3. If time passed and dose not taken, it's missed
                    if not was_taken:
                        print(f"❌ MISSED: {med['name']} scheduled for {time_str}")
                        missed_count += 1
                        
        if missed_count == 0:
            print("🎉 Excellent! No missed doses reported so far today.")
        print("-" * 50)


# ------------------------------------
# Main Console Interface
# ------------------------------------

def run_tracker():
    tracker = MedicineTracker()
    
    while True:
        print("\n=== Smart Medicine Tracker Menu ===")
        print("1. Add New Medicine")
        print("2. View All Medicines")
        print("3. View Today's Schedule")
        print("4. Mark Dose as Taken")
        print("5. Generate Missed Doses Report")
        print("6. Exit and Save")
        
        choice = input("Enter your choice (1-6): ").strip()
        
        try:
            if choice == '1':
                name = input("Enter Medicine Name: ")
                dosage = input("Enter Dosage (e.g., 10mg): ")
                # Keeping frequency simple for this version
                tracker.add_medicine(name, dosage)
                
            elif choice == '2':
                tracker.display_medicines()
                
            elif choice == '3':
                tracker.view_today_schedule()
                
            elif choice == '4':
                tracker.display_medicines()
                med_id = input("Enter ID of the medicine to mark as taken: ")
                tracker.mark_as_taken(med_id)
                
            elif choice == '5':
                tracker.generate_missed_report()
                
            elif choice == '6':
                tracker.save_data()
                print("👋 Thank you for using the Tracker. Goodbye!")
                break
                
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
        
        except ValueError:
            print("Invalid input. Please try again.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    run_tracker()