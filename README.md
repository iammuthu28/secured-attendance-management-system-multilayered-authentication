# Secure Attendance Management System (Django + ML)

This project implements a **multi-layered attendance tracking system** to ensure accuracy, reliability, and security in attendance management.  
Unlike traditional systems that are prone to manipulation, this solution integrates **device verification, biometric recognition, and geolocation tracking** to prevent fraud.  

This work was also published as an **IEEE-indexed research paper**.  

---

## Key Features
- **MAC Address Verification**  
  - Authenticates only registered mobile devices for marking attendance.  

- **Face Recognition (FaceNet)**  
  - Ensures the legitimate user is present during attendance marking.  

- **Geolocation Verification**  
  - Verifies user’s physical presence at the designated location by matching real-time GPS coordinates.  

- **Feedback Module**  
  - Allows users to report issues in any verification layer.  
  - Administrator reviews and validates reports before final attendance approval.  

- **Web Interface (Django)**  
  - ![Signup/Login system](homepage.png)
  - ![Attendance Dashboard](signup.png)
  - ![Attendance Page](attendancepage.png)
  - ![Database integration for secure storage](database.png)  

---

## Tech Stack
- **Backend:** Django (Python)  
- **Frontend:** HTML, CSS, Bootstrap  
- **Database:** SQLite / MySQL  
- **Machine Learning:** FaceNet for face recognition  
- **Other:** GPS & MAC Address verification modules  

---

## Project Workflow
1. User logs in through registered account.  
2. **Layer 1:** MAC address of device is checked.  
3. **Layer 2:** User face is verified via FaceNet.  
4. **Layer 3:** User GPS coordinates are compared with the designated location.  
5. Attendance marked if all verifications succeed.  
6. If an issue occurs → feedback module → admin validation.  

---

## Create a virtual environment & activate

- python -m venv venv
- venv\Scripts\activate   # Windows
- source venv/bin/activate   # Mac/Linux