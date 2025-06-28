🛡️ Cyber Aadhaar Search Dashboard
A futuristic Admin Portal built using Flask, where an admin can search a citizen’s Aadhaar number to get details like education, job history, and location — styled like a cyber hacker terminal.

🔥 Features
🔐 Admin Login System

🔍 Aadhaar-Based User Lookup

📚 Education & Job History Timeline

🧭 Live Location Mapping via Leaflet & Geolocation

👨‍💻 Cyberpunk-styled UI (green text on black terminal)

📁 JSON-based data source

🧱 Tech Stack
Python (Flask)

HTML, CSS, JavaScript

Leaflet.js for map

JSON (for mock database)

📁 Project Structure
pgsql
Copy
Edit
cyber-dashboard/
│
├── app.py                        # Flask app
├── db/
│   └── aadhar_sample.json       # Aadhaar data (fixed JSON)
│
├── templates/
│   ├── login.html               # Admin login page
│   ├── input.html               # Aadhaar search form
│   ├── profile_view.html        # User profile with location/map
│   └── cyber_dashboard.html     # Optional cyber terminal intro page
│
├── static/
│   └── user_location.js         # JavaScript to get user location and render Leaflet map
│
└── README.md                    # This file
🚀 How to Run
Clone or Download this repository:

bash
Copy
Edit
git clone https://github.com/Chand1919/cyber-dashboard.git
cd cyber-dashboard
Install dependencies (Flask):

bash
Copy
Edit
pip install flask
Run the Flask App:

bash
Copy
Edit
python app.py
Open in browser:

arduino
Copy
Edit
http://localhost:5000/
🔑 Admin Login
Username	Password
admin	1234

You can change credentials in app.py inside the /login route.

⚠️ Notes
Ensure aadhar_sample.json is valid JSON and placed under db/ folder.

For location features to work, the browser must allow location permissions.

This is a local demo, not connected to any real Aadhaar database.


📜 License
MIT License © 2025