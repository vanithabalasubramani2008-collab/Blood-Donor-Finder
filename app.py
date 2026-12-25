import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import mysql.connector
from config import Config

# Initialize Flask application
app = Flask(__name__)
app.config.from_object(Config)

# Database connection helpers
def get_db_connection(use_db=True):
    """
    Establishes and returns a connection to the MySQL database.
    """
    if use_db:
        return mysql.connector.connect(
            host=Config.DB_HOST,
            port=Config.DB_PORT,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME
        )
    else:
        return mysql.connector.connect(
            host=Config.DB_HOST,
            port=Config.DB_PORT,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD
        )

def init_db():
    """
    Initializes local databases automatically; hosted databases must be preconfigured.
    """
    conn = None
    try:
        is_vercel = os.environ.get('VERCEL') == '1'
        if not is_vercel:
            conn = get_db_connection(use_db=False)
            cursor = conn.cursor()
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {Config.DB_NAME}")
            cursor.close()
            conn.close()

        conn = get_db_connection(use_db=True)
        cursor = conn.cursor()
        
        # Check if donors table exists
        cursor.execute("SHOW TABLES LIKE 'donors'")
        table_exists = cursor.fetchone()
        
        if not table_exists:
            if is_vercel:
                print("The 'donors' table is missing. Initialize the configured database with database.sql.")
                cursor.close()
                return

            print("Table 'donors' does not exist. Executing database.sql...")
            sql_file_path = os.path.join(os.path.dirname(__file__), 'database.sql')
            if os.path.exists(sql_file_path):
                with open(sql_file_path, 'r', encoding='utf-8') as f:
                    sql_content = f.read()
                
                # Execute sql commands in database.sql using multi=True
                for result in cursor.execute(sql_content, multi=True):
                    # We need to exhaust the generator to execute all statements
                    if result.with_rows:
                        result.fetchall()
                conn.commit()
                print("Database tables and sample data initialized successfully.")
            else:
                print("database.sql file not found. Database table could not be initialized.")
        else:
            print("Database tables already exist.")
            
        cursor.close()
    except mysql.connector.Error as err:
        print(f"MySQL Error: {err}")
    except Exception as e:
        print(f"Error during database initialization: {e}")
    finally:
        if conn and conn.is_connected():
            conn.close()

# Initialize DB on start
init_db()

# --- ROUTES ---

@app.route('/')
def home():
    """Home landing page route."""
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Donor registration route with backend validation."""
    if request.method == 'POST':
        # Retrieve form data
        fullname = request.form.get('fullname', '').strip()
        age_str = request.form.get('age', '').strip()
        gender = request.form.get('gender', '').strip()
        blood_group = request.form.get('blood_group', '').strip()
        phone = request.form.get('phone', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        city = request.form.get('city', '').strip()
        address = request.form.get('address', '').strip()
        last_donation = request.form.get('last_donation', '').strip()
        availability = request.form.get('availability', 'Available').strip()

        # Backend Validation
        errors = []
        if not (fullname and age_str and gender and blood_group and phone and email and password and confirm_password and city and address):
            errors.append("All fields marked with '*' are required.")
            
        try:
            age = int(age_str)
            if age < 18 or age > 60:
                errors.append("Age must be between 18 and 60 years.")
        except ValueError:
            errors.append("Age must be a valid number.")

        if len(phone) != 10 or not phone.isdigit():
            errors.append("Phone number must contain exactly 10 digits.")

        if '@' not in email or '.' not in email:
            errors.append("Invalid email address format.")

        if len(password) < 8:
            errors.append("Password must be at least 8 characters long.")

        if password != confirm_password:
            errors.append("Password and Confirm Password do not match.")

        # If any validation fails, show error messages
        if errors:
            for error in errors:
                flash(error, 'error')
            return render_template('register.html')

        # Check if email already exists in DB
        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT id FROM donors WHERE email = %s", (email,))
            if cursor.fetchone():
                flash("Email address is already registered.", 'error')
                return render_template('register.html')

            # Hash password
            hashed_password = generate_password_hash(password)
            
            # Format last donation date for MySQL (empty string -> NULL)
            db_last_donation = last_donation if last_donation else None

            # Insert donor into database
            query = """
                INSERT INTO donors (fullname, age, gender, blood_group, phone, email, password, city, address, last_donation, availability, is_admin)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(query, (fullname, age, gender, blood_group, phone, email, hashed_password, city, address, db_last_donation, availability, 0))
            conn.commit()

            flash("Registration successful! Please login to continue.", 'success')
            return redirect(url_for('login'))

        except mysql.connector.Error as err:
            flash(f"Database error occurred: {err}", 'error')
            return render_template('register.html')
        finally:
            if conn and conn.is_connected():
                conn.close()

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User and Admin authentication route."""
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')

        if not email or not password:
            flash("Email and Password are required.", 'error')
            return render_template('login.html')

        conn = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            
            # Retrieve user details by email
            cursor.execute("SELECT * FROM donors WHERE email = %s", (email,))
            user = cursor.fetchone()

            if user and check_password_hash(user['password'], password):
                # Authentication successful, set session variables
                session['user_id'] = user['id']
                session['fullname'] = user['fullname']
                session['email'] = user['email']
                session['is_admin'] = user['is_admin']

                flash(f"Welcome back, {user['fullname']}!", 'success')
                
                # Route based on user role
                if user['is_admin'] == 1:
                    return redirect(url_for('admin_dashboard'))
                else:
                    return redirect(url_for('search'))
            else:
                flash("Invalid email or password.", 'error')
                return render_template('login.html')

        except mysql.connector.Error as err:
            flash(f"Database error occurred: {err}", 'error')
            return render_template('login.html')
        finally:
            if conn and conn.is_connected():
                conn.close()

    return render_template('login.html')

@app.route('/search')
def search():
    """Search donor configuration/setup page."""
    return render_template('search.html')

@app.route('/donor-list')
def donor_list():
    """Queries and renders list of matching donors based on Blood Group and City."""
    blood_group = request.args.get('blood_group', '').strip()
    city = request.args.get('city', '').strip()

    # Default to show all or filter if parameter exists
    query = "SELECT fullname, blood_group, city, address, phone, email, last_donation, availability FROM donors"
    params = []
    conditions = []

    # If blood group is selected and not 'Any'
    if blood_group and blood_group != 'Any':
        conditions.append("blood_group = %s")
        params.append(blood_group)
    
    # If city search query is provided
    if city:
        conditions.append("city LIKE %s")
        params.append(f"%{city}%")

    # Combine query conditions
    if conditions:
        query += " WHERE " + " AND ".join(conditions)
    
    # Do not show admin user in the public search list
    if conditions:
        query += " AND is_admin = 0"
    else:
        query += " WHERE is_admin = 0"

    # Order by availability and name
    query += " ORDER BY availability ASC, fullname ASC"

    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(query, tuple(params))
        donors = cursor.fetchall()
        
        # Convert date to string format for rendering nicely
        for d in donors:
            if d['last_donation']:
                d['last_donation'] = d['last_donation'].strftime('%Y-%m-%d')
                
        return render_template('donorlist.html', donors=donors, search_blood=blood_group, search_city=city)
        
    except mysql.connector.Error as err:
        flash(f"Database error: {err}", 'error')
        return render_template('donorlist.html', donors=[], search_blood=blood_group, search_city=city)
    finally:
        if conn and conn.is_connected():
            conn.close()

@app.route('/admin')
def admin_dashboard():
    """Admin Dashboard displaying system stats and donor list in tabular view."""
    # Authorization check
    if 'user_id' not in session or session.get('is_admin') != 1:
        flash("Access Denied. Admin privileges required.", 'error')
        return redirect(url_for('login'))

    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        # Get overall stats (excluding administrative account from metrics counts if desired, or include them)
        # Let's count only actual non-admin donors or all
        cursor.execute("SELECT COUNT(id) as total FROM donors WHERE is_admin = 0")
        total_donors = cursor.fetchone()['total']

        cursor.execute("SELECT COUNT(id) as total FROM donors WHERE availability = 'Available' AND is_admin = 0")
        available_donors = cursor.fetchone()['total']

        cursor.execute("SELECT COUNT(id) as total FROM donors WHERE availability = 'Unavailable' AND is_admin = 0")
        unavailable_donors = cursor.fetchone()['total']

        # Get list of all registered donors (including admins if appropriate, or exclude them)
        # Let's select all but order them
        cursor.execute("SELECT id, fullname, age, gender, blood_group, phone, email, city, address, last_donation, availability, is_admin FROM donors ORDER BY id ASC")
        donors = cursor.fetchall()

        # Format donation date for presentation
        for d in donors:
            if d['last_donation']:
                d['last_donation'] = d['last_donation'].strftime('%Y-%m-%d')

        return render_template('admin.html', 
                               total_donors=total_donors, 
                               available_donors=available_donors, 
                               unavailable_donors=unavailable_donors, 
                               donors=donors)
                               
    except mysql.connector.Error as err:
        flash(f"Database error: {err}", 'error')
        return render_template('admin.html', total_donors=0, available_donors=0, unavailable_donors=0, donors=[])
    finally:
        if conn and conn.is_connected():
            conn.close()

@app.route('/edit-donor/<int:id>')
def edit_donor(id):
    """Retrieve donor details for edit page (Admin only)."""
    if 'user_id' not in session or session.get('is_admin') != 1:
        flash("Access Denied. Admin privileges required.", 'error')
        return redirect(url_for('login'))

    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM donors WHERE id = %s", (id,))
        donor = cursor.fetchone()
        
        if not donor:
            flash("Donor record not found.", 'error')
            return redirect(url_for('admin_dashboard'))

        # Format date for input field type="date"
        if donor['last_donation']:
            donor['last_donation'] = donor['last_donation'].strftime('%Y-%m-%d')
        else:
            donor['last_donation'] = ''

        return render_template('edit_donor.html', donor=donor)

    except mysql.connector.Error as err:
        flash(f"Database error: {err}", 'error')
        return redirect(url_for('admin_dashboard'))
    finally:
        if conn and conn.is_connected():
            conn.close()

@app.route('/update-donor/<int:id>', methods=['POST'])
def update_donor(id):
    """Update donor details in database (Admin only)."""
    if 'user_id' not in session or session.get('is_admin') != 1:
        flash("Access Denied. Admin privileges required.", 'error')
        return redirect(url_for('login'))

    # Retrieve updated form details
    fullname = request.form.get('fullname', '').strip()
    age_str = request.form.get('age', '').strip()
    gender = request.form.get('gender', '').strip()
    blood_group = request.form.get('blood_group', '').strip()
    phone = request.form.get('phone', '').strip()
    email = request.form.get('email', '').strip()
    city = request.form.get('city', '').strip()
    address = request.form.get('address', '').strip()
    last_donation = request.form.get('last_donation', '').strip()
    availability = request.form.get('availability', 'Available').strip()

    # Basic backend checks
    errors = []
    if not (fullname and age_str and gender and blood_group and phone and email and city and address):
        errors.append("All required fields must be filled.")
        
    try:
        age = int(age_str)
        if age < 18 or age > 60:
            errors.append("Age must be between 18 and 60.")
    except ValueError:
        errors.append("Age must be a valid number.")

    if len(phone) != 10 or not phone.isdigit():
        errors.append("Phone number must contain exactly 10 digits.")

    if '@' not in email or '.' not in email:
        errors.append("Invalid email address format.")

    if errors:
        for error in errors:
            flash(error, 'error')
        return redirect(url_for('edit_donor', id=id))

    # Save to database
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Check if email is used by another donor
        cursor.execute("SELECT id FROM donors WHERE email = %s AND id != %s", (email, id))
        if cursor.fetchone():
            flash("Email address is already in use by another donor.", 'error')
            return redirect(url_for('edit_donor', id=id))

        db_last_donation = last_donation if last_donation else None

        query = """
            UPDATE donors
            SET fullname = %s, age = %s, gender = %s, blood_group = %s, phone = %s,
                email = %s, city = %s, address = %s, last_donation = %s, availability = %s
            WHERE id = %s
        """
        cursor.execute(query, (fullname, age, gender, blood_group, phone, email, city, address, db_last_donation, availability, id))
        conn.commit()

        flash("Donor record updated successfully.", 'success')
        return redirect(url_for('admin_dashboard'))

    except mysql.connector.Error as err:
        flash(f"Database error: {err}", 'error')
        return redirect(url_for('edit_donor', id=id))
    finally:
        if conn and conn.is_connected():
            conn.close()

@app.route('/delete-donor/<int:id>', methods=['POST'])
def delete_donor(id):
    """Delete a donor record (Admin only)."""
    if 'user_id' not in session or session.get('is_admin') != 1:
        flash("Access Denied. Admin privileges required.", 'error')
        return redirect(url_for('login'))

    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Check if trying to delete themselves (logged in admin)
        if id == session.get('user_id'):
            flash("You cannot delete your own logged-in administrator account.", 'error')
            return redirect(url_for('admin_dashboard'))

        cursor.execute("DELETE FROM donors WHERE id = %s", (id,))
        conn.commit()
        
        flash("Donor record deleted successfully.", 'success')
    except mysql.connector.Error as err:
        flash(f"Database error: {err}", 'error')
    finally:
        if conn and conn.is_connected():
            conn.close()
            
    return redirect(url_for('admin_dashboard'))

@app.route('/logout')
def logout():
    """Clears user session and logs out."""
    session.clear()
    flash("You have successfully logged out.", 'success')
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(
        debug=True,
        host=os.environ.get('HOST', '0.0.0.0'),
        port=int(os.environ.get('PORT', '5000'))
    )
