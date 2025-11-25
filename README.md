# Smart-Medicine-Reminder-and-Tracker
Course: Introduction to Problem Solving & Programming (IPSP) Student Name: ADARSH KUMAR RAIWAL Registration Number: 25BCY10183
This project is a Python-based console application designed to help individuals remember and track their daily medicine schedules. It automates the routine task of medicine adherence by providing scheduling, tracking, and reporting without complex databases or GUIs.




✨ Features
Medicine Management: Allow users to define the name, dosage, and intake time for new medicines.




Data Persistence: Uses a lightweight JSON file (tracker.json) to store medicine schedules and intake logs, ensuring data is saved even after the program exits.





Time-Based Reminders: The application operates in a continuous loop to check the current system time and trigger reminders when a dose is due.


Dose Logging: Users can mark a dose as "Taken" or "Missed", updating the compliance history in real-time.



Compliance Statistics: Provides statistics and reports, including adherence percentage per medicine and a report of missed doses.

User Interface: Simple, console-based interface for ease of use and reduced complexity.


⚙️ Technical Implementation
The project applies several core Python concepts taught in the IPSP course.

1. Core Concepts Used

Concept	Application in Project	Report Source
List & Nested Lists	
Medicine details and log entries are stored as dictionaries within lists. This allows for easy iteration, retrieval, and updating of records. 



File Handling (JSON)	
The json module is used to read and write data to the tracker.json file. This is crucial for data persistence. 



Functions (Modularity)	
The code is divided into logical functions (e.g., add_medicine(), start_reminder_loop()) to enhance readability, reusability, and follow the top-down problem-solving approach. 




Control Structures	
A while True loop is used to keep the reminder system running continuously, and if-elif-else blocks are used for menu selection, time matching, and validating user input. 








2. General Algorithm Flow

Start: Initialize the program.

Load Data: Load existing medicine data and logs from tracker.json.


Display Menu: Present options (Add Medicine, View Stats, Start Reminder Loop, Exit).


Handle Input: Accept user input and execute the corresponding function (e.g., read name/time and store if adding medicine).

Reminder Loop: If the reminder is started, the system continuously checks the current time against schedules. If they match, a reminder is displayed.

Log Update: When the user marks "Taken" or "Missed," the JSON file is updated to reflect the new log entry.

Exit: Save the final state to the JSON file and stop the program.

🚀 Usage Instructions
Prerequisites

Python 3.x must be installed on your system.

No external libraries are required (only standard Python libraries: json, datetime).

Running the Application

Clone the Repository:

Bash
git clone [YOUR_REPO_LINK]
cd smart-medicine-tracker
Ensure Initialization: Verify that the tracker.json file exists and contains the initial structure:

JSON
{
    "medicines": [],
    "intake_logs": []
}
Execute the Code:

Bash
python medicine_tracker.py
Follow the Menu: Use the console menu (1-6) to interact with the application.

📁 Files and Folders Structure
The repository must follow this specific structure for successful automated evaluation:

smart-medicine-tracker/
├── medicine_tracker.py       <-- The main Python source code.
├── README.md                  <-- This documentation file.
├── tracker.json               <-- The data persistence file (initialized with empty lists).
|
├── /screenshots               <-- REQUIRED folder for static images.
│   └── schedule_view.png      <-- Example: Screenshot of the daily schedule output.
│   └── medicine_list.png      <-- Example: Screenshot of the medicine list.
|
└── /recordings                <-- REQUIRED folder for video demonstration.
    └── demo.mp4               <-- A short screen recording of core functionality (Add, Track, Report).
