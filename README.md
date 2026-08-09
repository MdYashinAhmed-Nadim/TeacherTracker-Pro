<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=32&pause=1000&color=A6E3A1&center=true&vCenter=true&width=650&lines=%F0%9F%8E%93+TeacherTracker+Pro;Academic+Scheduling%2C+Reimagined;Book+a+Slot.+No+Chaos.+No+Conflicts." alt="Typing SVG" />

### An Enterprise-Grade Desktop System for Academic Schedule Management & Slot Booking

<br/>

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![PyQt5](https://img.shields.io/badge/GUI-PyQt5-41CD52?style=for-the-badge&logo=qt&logoColor=white)](https://pypi.org/project/PyQt5/)
[![SQLite](https://img.shields.io/badge/Database-SQLite3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Security](https://img.shields.io/badge/Auth-SHA--256-FF6F00?style=for-the-badge&logo=lock&logoColor=white)](#-security--data-privacy)
[![License](https://img.shields.io/badge/License-MIT-CBA6F7?style=for-the-badge&logo=open-source-initiative&logoColor=white)](#)
[![Status](https://img.shields.io/badge/Status-Active-A6E3A1?style=for-the-badge&logo=statuspage&logoColor=white)](#)

<br/>

<img src="https://img.shields.io/github/stars/MdYashinAhmed-Nadim/TeacherTracker?style=social" alt="Stars"/>
<img src="https://img.shields.io/github/forks/MdYashinAhmed-Nadim/TeacherTracker?style=social" alt="Forks"/>
<img src="https://img.shields.io/github/watchers/MdYashinAhmed-Nadim/TeacherTracker?style=social" alt="Watchers"/>

</div>

<br/>

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="100%">
</div>

<br/>

## 📌 Table of Contents

| | | |
|---|---|---|
| 📖 [Overview](#-overview) | ✨ [Key Features](#-key-features) | 🏗️ [System Architecture](#-system-architecture) |
| 🛠️ [Tech Stack](#-tech-stack) | 🚀 [Installation & Getting Started](#-installation--getting-started) | 🔒 [Security & Data Privacy](#-security--data-privacy) |
| 🤝 [Contributing](#-contributing) | 👤 [Author & Acknowledgments](#-author--acknowledgments) | |

---

## 📖 Overview

**TeacherTracker Pro** is a modern desktop application engineered to streamline communication between university faculty and students. It eliminates scheduling conflicts during consultation hours by providing **real-time slot availability tracking** and an **instant appointment booking pipeline**.

Built using a clean **Model-View-Controller (MVC)** layered architecture, the app offers robust user authentication, dynamic data handling via SQLite, and an intuitive dark-themed user interface.

> 💡 **In short:** No more "Sir, are you free?" DMs at 2 AM. Just book a slot and go.

---

## ✨ Key Features

<table>
<tr>
<td width="50%" valign="top">

### 🔐 Authentication & Security
- **Multi-Role Registration** — dedicated flows for **Teachers** and **Students**
- **Cryptographic Protection** — passwords hashed via **SHA-256** before storage
- **Session Management** — secure login/logout with active session tracking

</td>
<td width="50%" valign="top">

### 👨‍🏫 Teacher Module
- **Schedule Management** — add office hours & consultation slots dynamically
- **Interactive Control** — delete obsolete or incorrect entries from the dashboard
- **Booking Oversight** — real-time visibility into who booked what

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🎓 Student Module
- **Live Faculty Search** — browse schedules across departments (CSE, SWE, EEE, etc.)
- **One-Click Booking** — instant reservation of available slots
- **Real-Time Status Indicators** — clear `AVAILABLE` vs `BOOKED` visual cues

</td>
<td width="50%" valign="top">

### 🎨 UI & UX
- **Modern Dark Theme** — Catppuccin-inspired palette for contrast & comfort
- **Interactive Tables** — dynamic PyQt5 widgets with inline action buttons
- **Responsive Dashboards** — role-based views for teachers and students

</td>
</tr>
</table>

---

## 🏗️ System Architecture

The codebase follows a modular design pattern, separating UI views from business logic and the database access layer:

```text
TeacherTracker/
│
├── 📁 config/                 # Service keys & app configuration
├── 📁 models/                 # Data model definitions
├── 📁 services/               # Core business logic
│   ├── 📄 auth_service.py     # Database queries, authentication & password hashing
│   ├── 📄 slot_engine.py      # Slot availability logic & calculations
│   └── 📄 firebase_service.py # Remote database integration module
│
├── 📁 views/                  # PyQt5 Graphical Interface
│   ├── 📄 login_view.py       # Authentication view (Login/Signup switcher)
│   └── 📄 dashboard_view.py   # Role-based dashboard UI & action handlers
│
├── 📄 .gitignore              # Ignores local databases & API keys
├── 📄 main.py                 # Application entry point & controller
└── 📄 README.md               # Project documentation
```

<div align="center">

```mermaid
flowchart TD
    A[👤 User Launches App] --> B{Login or Signup?}
    B -->|Signup| C[Choose Role: Teacher / Student]
    B -->|Login| D[auth_service.py verifies credentials]
    C --> D
    D --> E{Role Check}
    E -->|Teacher| F[👨‍🏫 Teacher Dashboard]
    E -->|Student| G[🎓 Student Dashboard]
    F --> H[Add / Delete Slots via slot_engine.py]
    G --> I[Browse & Book Slots via slot_engine.py]
    H --> J[(SQLite Database)]
    I --> J
    J --> K[🔄 Real-Time Status Sync]
```

</div>

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Language** | Python 3.8+ |
| **GUI Framework** | PyQt5 |
| **Database** | SQLite3 (local), Firebase (optional remote sync) |
| **Security** | SHA-256 password hashing |
| **Architecture** | MVC (Model-View-Controller) |

---

## 🚀 Installation & Getting Started

### Prerequisites
- Python **3.8** or higher
- `pip` package manager

### Steps

```bash
# 1️⃣ Clone the repository
git clone https://github.com/MdYashinAhmed-Nadim/TeacherTracker.git
cd TeacherTracker

# 2️⃣ Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# 3️⃣ Install dependencies
pip install -r requirements.txt

# 4️⃣ Run the application
python main.py
```

> ⚙️ **Configuration:** Add your Firebase / service keys inside the `config/` directory before running, if remote sync is enabled.

---

## 🔒 Security & Data Privacy

- 🔐 All user passwords are hashed using **SHA-256** before being written to the database — plaintext passwords are never stored.
- 🗄️ Local SQLite databases and API keys are excluded from version control via `.gitignore`.
- 🧾 Session tokens are managed to prevent unauthorized dashboard access.

> ⚠️ This project is intended for academic/demo use. For production deployment, consider upgrading to salted password hashing (e.g., `bcrypt`) and enforcing HTTPS for any remote sync endpoints.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 👤 Author & Acknowledgments

<div align="center">

**Built with ❤️ and a lot of coffee ☕**

[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/MdYashinAhmed-Nadim)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/mdyashinahmednadim/)

<br/>

⭐ **If you found this project useful, consider giving it a star!** ⭐

<img src="https://user-images.githubusercontent.com/74038190/212284158-e840e285-664b-44d7-b79b-e264b5e54825.gif" width="100%">

</div>
