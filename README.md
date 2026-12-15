User Profile Card Generator

A simple web application that allows users to create personalized profile cards by entering their name, a short bio, and a profile image URL. It is built for users who want to create and display a basic online profile.

Built With

- Python
- Flask
- HTML
- CSS
- JavaScript (Fetch API)

Features

- Generate a profile card using user details.
- Validate name, bio, and image URL.
- Name limited to 60 characters.
- Bio limited to 280 characters.
- Image URL limited to 500 characters and must start with "https://".
- Display validation error messages.
- Safely display user text using JavaScript "textContent".

Run It on Your Computer

Requirements: Python 3.10 or newer.

Windows (PowerShell)

Install Flask:

py -m pip install flask

Start the application:

py app.py

Open your browser and visit:

"http://127.0.0.1:5000"

API

Method| Path| Description
POST| "/profile"| Validates profile details and returns JSON data.

How I Tested It

- Tested successful profile generation.
- Tested empty and excessively long names.
- Tested bio length validation.
- Tested invalid and excessively long image URLs.
- Tested invalid JSON requests.
- Tested safe rendering of HTML-like text using "textContent".

Official checker result: 23 passed, 0 failed.

Project Structure

User_Profile_Card_Generator/
│
├── app.py
├── README.md
│
├── static/
│   ├── style.css
│   └── script.js
│
└── templates/
    └── index.html

What I Learned

- Building a Flask web application.
- Connecting frontend and backend using Fetch API.
- Creating and validating REST API requests.
- Handling JSON responses and errors.
- Safely displaying user-provided text.
- Testing API functionality.

## Screenshots

### Successful Profile Generation
![Valid Profile](valid-profile.png)

### Invalid Input Validation
![Invalid Input](invalid-input.png)

Credits

Developed as part of the VirtualWorks Full Stack Development Internship – Task 2: User Profile Card Generator.