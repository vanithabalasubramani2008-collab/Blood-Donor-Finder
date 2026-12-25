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
2. **MySQL**: Use an existing MySQL Server installation or install XAMPP from [apachefriends.org](https://www.apachefriends.org/) for its bundled MySQL server. Apache is not required.

### Step 2: Start MySQL Server

Start the MySQL service from Windows Services (for example, `MySQL80`) or click **Start** next to **MySQL** in the XAMPP Control Panel. Flask serves the web app itself; Apache is not needed.

### Step 3: Setup Virtual Environment & Install Dependencies

Open your command line terminal (PowerShell or Command Prompt) in the project root directory (`BloodDonorFinder/`) and run:

```bash
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Step 4: Configure Database Settings

The app defaults to XAMPP's usual local settings (`root` with an empty password). If your existing MySQL installation uses a password or a different account, create a `.env` file in the project root (it is ignored by Git) with your existing connection settings:

```dotenv
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_existing_mysql_password
DB_NAME=blood_donor_finder
SECRET_KEY=replace_with_a_long_random_value
```

Use the MySQL account you already configured; do not reset its password. Keep the real password only in `.env`, not in `config.py` or source control. Locally, the application creates the database and imports the schema and sample accounts when the `donors` table is missing. `database.sql` can be safely applied to an existing database; it does not drop donor records.

### Step 5: Start the Flask Application

Run the application with the following command:

```bash
.\.venv\Scripts\python.exe app.py
```

*The Flask server will start on `0.0.0.0:5000`, which allows access from other devices on the same Wi-Fi/LAN network.*
*The application will automatically connect to MySQL, create the `blood_donor_finder` database, and import all structure and sample records from `database.sql`.*

### Step 6: Open the Web Application

Open your browser and navigate to:
👉 **[http://127.0.0.1:5000](http://127.0.0.1:5000)** from the host computer.
For a phone or another computer on the same network, find the host computer's IPv4 address (run `ipconfig`) and open `http://<HOST_IPV4_ADDRESS>:5000`, for example `http://192.168.1.20:5000`.

When reopening the project in VS Code, start the MySQL service if needed, open a terminal in the project root, and run:

```powershell
.\.venv\Scripts\python.exe app.py
```

If port 5000 is already in use, set a different port before starting the app:

```powershell
$env:PORT = "5001"
.\.venv\Scripts\python.exe app.py
```

Then open `http://127.0.0.1:5000` (or the port you selected) in your browser. Keep the terminal open while using the app; press `Ctrl+C` there to stop the server.

---

### Deploying to Vercel

Vercel cannot connect to MySQL running on your laptop. Use a hosted MySQL-compatible database and make sure its network settings permit connections from your Vercel deployment.

1. Create or select a database with your hosted database provider. If it does not yet have a `donors` table, run `database.sql` in that database's SQL console; it creates the table and adds sample accounts without deleting existing donor records. Do not run it if the table is already initialized unless you want the sample accounts added.
2. In Vercel, open your project **Settings → Environment Variables** and add these values from your database provider:

   | Name | Value |
   | --- | --- |
   | `DB_HOST` | Database hostname only (not `localhost` and no `https://`) |
   | `DB_PORT` | Database port, usually `3306` |
   | `DB_USER` | Database username |
   | `DB_PASSWORD` | Database password |
   | `DB_NAME` | The database name provisioned by your provider |
   | `SECRET_KEY` | A long, random secret value |

   Add the variables to **Production** (and **Preview** if needed). Never commit database credentials or put them in frontend code.
3. Redeploy the project so the new environment variables are applied. Vercel does not receive your local `.env` file. The app uses the existing hosted schema; it does not try to create databases or tables from a Vercel function.

If the page still reports a database error, check that the Vercel variables match the provider's connection details, that the database is reachable from the deployment, and that `database.sql` has been run against the selected database.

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
