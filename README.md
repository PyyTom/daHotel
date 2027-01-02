# 🏨 daHotel — PMS & Web Booking Engine

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flet](https://img.shields.io/badge/UI-Flet-007ACC?style=for-the-badge)](https://flet.dev/)
[![Flask](https://img.shields.io/badge/Web-Flask-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)

**daHotel** is a lightweight all-in-one solution for managing small and medium-sized hospitality properties. It combines a real-time **Desktop Control Panel (PMS)** for the front desk with a **Web Booking Engine** for end customers, sharing a unified SQLite database architecture.

---
## 📸 System Gallery

### 🌐 Web Booking Engine & Management Flow (Flask)

<p align="center">
  <img width="850" alt="System View 3" src="https://github.com/user-attachments/assets/6f998eb5-7a04-4e24-8147-38ccbc1d8406" />
  <br><br>
  <img width="850" alt="System View 2" src="https://github.com/user-attachments/assets/11e146c4-612a-4393-8bd5-390edaf99875" />
  <br><br>
  <img width="850" alt="System View 1" src="https://github.com/user-attachments/assets/8a1d5fb3-dbd7-4110-9837-76f466771c20" />
  <br><br>
</p>

### 🖥️ Front Desk Administrative Panel (Flet)

  <p align="center">
    <img width="850" alt="System View 9" src="https://github.com/user-attachments/assets/aa101bf2-deac-4e17-ae67-281ff25abbe1" />
    <br><br>
    <img width="850" alt="System View 8" src="https://github.com/user-attachments/assets/c510c829-fa0e-4c1e-8927-5e5185f901f4" />
    <br><br>
    <img width="850" alt="System View 7" src="https://github.com/user-attachments/assets/331584e6-da0f-4bf2-ac9d-077d21a1e12d" />
    <br><br>
    <img width="850" alt="System View 6" src="https://github.com/user-attachments/assets/360ca89b-aaef-4c6c-b8b6-c43e36645c74" />
    <br><br>
    <img width="850" alt="System View 4" src="https://github.com/user-attachments/assets/08a1efce-f35a-46da-94e3-f31ecc33a800" />
    <br><br>
    <img width="850" alt="System View 5" src="https://github.com/user-attachments/assets/c4ec1121-5690-4538-ab8b-a8764c272d01" />
    <br><br>
  </p>

---

## 🚀 Key Features

### 🖥️ Front Desk Administrative Panel (`Flet`)
- **Dynamic Initial Setup:** Configure floors, number of rooms, and base nightly rate.
- **Interactive Room Map:** Color-coded visual status indicators:
  * 🟢 **FREE** (`FREE`)
  * 🔴 **OCCUPIED** (`OCCUPIED`)
  * 🔵 **RESERVED** (`RESERVED`)
  * 🟠 **MAINTENANCE** (`MAINTENANCE`)
- **Stay Management:** Check-in, Check-out, and direct billing module.
- **Extra Charges:** Quickly add additional services (minibar, laundry, room service) with instant invoice updates.
- **Dark / Light Mode:** Quick visual theme toggle.

### 🌐 Web Booking Engine (`Flask` + `Jinja2`)
- **Availability Search:** Query by check-in date and number of nights.
- **Room Selection:** Displays available options organized by floor and price.
- **Direct Confirmation:** Guest registration and automatic calculation of the total amount due.
- **Full Synchronization:** Bookings made via the web are automatically reflected in the front desk panel with the `RESERVED` status.

---

## 🛠️ Project Architecture

```text
daHotel/
├── main.py        # Desktop app entry point (Flet)
├── web.py         # Web server and booking engine endpoints (Flask)
├── db.py          # Persistence layer and data logic (SQLite3)
├── ui.py          # Reusable Flet UI wrappers and components
├── templates/
│   └── index.html # HTML/Jinja2 template for the web booking process
└── requirements.txt
```