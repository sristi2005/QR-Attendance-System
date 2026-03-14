# QR-Based Attendance Management System

A web-based attendance management system built using Django that allows students to mark attendance through QR code scanning while enabling faculty to manage and monitor attendance records efficiently.

## 🚀 Features

- QR code based attendance marking
- Separate dashboards for Faculty and Students
- Secure storage of attendance records
- Automatic attendance tracking
- Simple and user-friendly interface
- Real-time attendance management

## 🛠 Tech Stack

- Backend: Python
- Framework: Django
- Libraries: qrcode, Pillow, socket
- Database: SQLite3
- Frontend: HTML, CSS, JavaScript
- Tools: VS Code, Git, GitHub

## 📂 Project Structure

```
QR-Attendance-System
│
├── FacultyView/          # Faculty dashboard and functionalities
├── StudentView/          # Student interface for attendance
├── QR_Attendance_System/ # Main Django project configuration
├── manage.py             # Django management file
├── requirements.txt      # Project dependencies
└── db.sqlite3            # Local database (ignored in GitHub)
```

## ⚙ Installation & Setup

1️⃣ Clone the repository

```
git clone https://github.com/YOUR_USERNAME/QR-Attendance-System.git
```

2️⃣ Navigate to project folder

```
cd QR-Attendance-System
```

3️⃣ Install dependencies

```
pip install -r requirements.txt
```

4️⃣ Run the server

```
python manage.py runserver
```

5️⃣ Open in browser

```
http://127.0.0.1:8000/
```

## 🎯 Future Improvements

- QR code generation for each lecture
- Email notifications for attendance
- Admin analytics dashboard
- Integration with face recognition

## 👩‍💻 Author

Sristi Banerjee  
B.Tech CSE (AI & ML)

---

⭐ If you found this project useful, consider giving it a star!
