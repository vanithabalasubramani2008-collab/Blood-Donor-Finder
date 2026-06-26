# Blood Donor Finder – A Web-Based Blood Donation Management System

Blood Donor Finder is a responsive, feature-rich, and professionally designed web application that connects voluntary blood donors with people in urgent need of blood transfusion. Built using Python Flask and MySQL, this application provides an easy-to-use search engine for donors, a self-registration system for volunteers, and an administrative dashboard to manage records.

---

## 🛠️ Technology Stack

* **Frontend**: HTML5, Custom CSS3 (Modern, responsive grid layout with a premium red/white/light-grey aesthetic), Vanilla JavaScript.
* **Backend**: Python Flask (handling routing, session management, and server-side form validations).
* **Database**: MySQL (storing donor records securely with parameterized queries).
* **Authentication**: Session-based login with hashed passwords using Werkzeug.

No external client-side libraries (like Bootstrap, Tailwind, React) are used, making it lightweight and fully customized.

---

## 📂 Project Directory Structure

```text
BloodDonorFinder/
│
├── app.py                  # Flask application backend
├── config.py               # Database and configuration file
├── database.sql            # MySQL database script (tables + sample data)
├── requirements.txt        # Python dependency specifications
├── README.md               # Setup & usage instructions (this file)
│
├── static/                 # Static asset directories
│   ├── css/
│   │   └── style.css       # Custom stylesheet
│   ├── js/
│   │   └── script.js       # Client-side validation, toggles, modal controller
│   └── images/             # Folder for image assets
│       └── readme.txt      
│
└── templates/              # HTML layout templates
    ├── base.html           # Main base template (navigation + footer)
    ├── index.html          # Landing home page
    ├── register.html       # Donor registration form
    ├── login.html          # Login portal
    ├── search.html         # Donor search parameters
    ├── donorlist.html      # Search results cards
    ├── admin.html          # Admin panel dashboard (with details modal)
    └── edit_donor.html     # Pre-populated donor edit form
```

---

## ⚡ Key Features

1. **Responsive Header & Navigation**: Dynamic navigation options adapting automatically to whether a user is logged in or out, plus a responsive hamburger menu for mobile devices.
2. **Hero Landing Page**: Clean introduction detailing donor qualifications and platform details, featuring modern call-to-actions.
3. **Rigorous Client-side Validation (JS)**:
   * Fields are checked for completeness.
   * Age limit of 18–60 is enforced.
   * Email is verified for valid structure.
   * Phone number must contain exactly 10 digits.
   * Password requires a minimum of 8 characters.
   * Password and confirm password must match exactly.
4. **Backend Security**: Form validations are verified server-side, passwords are encrypted, and all SQL queries are parameterized to prevent SQL Injection.
5. **Dynamic Search Page**: Allows anyone to search for donors filtering by blood group and city. Results are shown as responsive cards, including direct contact links (`tel:` / `mailto:`).
6. **Robust Admin Dashboard**:
   * Overview statistics (total registered donors, count of available / unavailable donors).
   * Tabular list of all records.
   * **View Details Modal**: View a donor's profile inside a pop-up window without leaving the dashboard.
   * **Edit Profile**: Update a donor's contact details, availability, and donation records.
   * **Safe Deletions**: Deletes records only after checking confirmation through JavaScript dialogs.
7. **Automated Database Setup**: The application automatically creates the database and populates it with tables and sample records on startup, making testing effortless.

---

## 🚀 How to Run the Project Locally

Follow these step-by-step instructions to get the application running on your Windows PC using XAMPP (MySQL) and Flask.

### Step 1: Install Prerequisites

1. **Python**: Download and install Python (version 3.8 or higher) from [python.org](https://www.python.org/downloads/). Ensure you check **"Add Python to PATH"** during installation.
2. **XAMPP**: Download and install XAMPP from [apachefriends.org](https://www.apachefriends.org/).

### Step 2: Start MySQL Server in XAMPP

1. Open the **XAMPP Control Panel**.
2. Click **Start** next to the **MySQL** service (Apache is not needed since Flask runs its own web server, but you can start Apache if you want to use phpMyAdmin).

### Step 3: Setup Virtual Environment & Install Dependencies

Open your command line terminal (PowerShell or Command Prompt) in the project root directory (`BloodDonorFinder/`) and run:

```bash
# 1. Create a virtual environment
python -m venv venv

# 2. Activate the virtual environment
# In PowerShell:
.\venv\Scripts\Activate.ps1
# Or in Command Prompt:
.\venv\Scripts\activate.bat

# 3. Install required Python packages
pip install -r requirements.txt
```

### Step 4: Configure Database Settings (Optional)

Open `config.py` in an editor. By default, XAMPP configures MySQL with:
* **Host**: `localhost`
* **User**: `root`
* **Password**: `""` (Empty password)

If your local MySQL uses a different username or password, update the database credentials inside `config.py` accordingly.

### Step 5: Start the Flask Application

Run the application with the following command:

```bash
python app.py
```

*The Flask server will start. You will see output showing that the server is running on `http://127.0.0.1:5000/`.*
*The application will automatically connect to MySQL, create the `blood_donor_finder` database, and import all structure and sample records from `database.sql`.*

### Step 6: Open the Web Application

Open your browser and navigate to:
👉 **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

---

## 🧪 Testing Credentials

The system comes preloaded with **11 test accounts**.
The password for **all** preloaded accounts is: `password123`

### 🔑 Administrator Login
* **Email**: `admin@blooddonor.com`
* **Password**: `password123`
*(Admin login unlocks access to the Admin Dashboard `/admin`)*

### 🩸 Regular Donor Logins (Sample Data)
You can log in with any of these donor emails to test:
* **Email**: `amit.sharma@email.com` (Blood Group: `A+`, City: `Mumbai`)
* **Email**: `priya.patel@email.com` (Blood Group: `O-`, City: `Delhi`)
* **Email**: `rahul.verma@email.com` (Blood Group: `B+`, City: `Bangalore`, Status: `Unavailable`)
* **Email**: `sneha.rao@email.com` (Blood Group: `AB+`, City: `Bangalore`)
* **Email**: `vikram.singh@email.com` (Blood Group: `A-`, City: `Chennai`)
* **Email**: `ananya.sen@email.com` (Blood Group: `O+`, City: `Kolkata`)
* **Email**: `siddharth.nair@email.com` (Blood Group: `B-`, City: `Hyderabad`)
* **Email**: `pooja.joshi@email.com` (Blood Group: `A+`, City: `Pune`, Status: `Unavailable`)
* **Email**: `rohan.das@email.com` (Blood Group: `AB-`, City: `Delhi`)
* **Email**: `neha.gupta@email.com` (Blood Group: `O+`, City: `Mumbai`)
