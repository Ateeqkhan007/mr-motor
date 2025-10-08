# Mr. Motor Application Setup Guide

## Prerequisites
1. **MySQL Server** - Install MySQL Server 8.0 or higher
2. **Python 3.11** - As specified in Pipfile
3. **Node.js** - For webpack bundling (optional, bundle.js already exists)

## Step 1: Database Setup

### Install MySQL (if not already installed)
- Download and install MySQL Server from https://dev.mysql.com/downloads/mysql/
- During installation, set root password as `Comeds@1t` (as configured in the app)
- Start MySQL service

### Create Database and Tables
1. Open MySQL Command Line or MySQL Workbench
2. Run the SQL script: `database_setup.sql`

```bash
mysql -u root -p < database_setup.sql
```

## Step 2: Install Python Dependencies

The application uses Pipfile but has some missing dependencies. Install them:

```bash
# Install pipenv if not already installed
pip install pipenv

# Install dependencies from Pipfile
pipenv install

# Install additional required packages
pipenv install flask-wtf wtforms flask-mail flask-mysqldb passlib password-strength pdfkit twilio sendgrid flask-cors

# Or install globally with pip
pip install flask flask-sqlalchemy flask-wtf wtforms flask-mail flask-mysqldb mysql-connector-python passlib password-strength pdfkit twilio sendgrid flask-cors
```

## Step 3: Configuration Updates

### Update Database Connection
The app has inconsistent database passwords. Update `app.py` line 57:

```python
# Change this line:
conn = mysql.connector.connect(
    host="localhost", database="mr_motor", user="root", password="Comeds@1t"
)

# Make sure it matches line 48:
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql://root:Comeds@1t@localhost/mr_motor"
```

### Create Required Directories
```bash
mkdir -p "Static/Images/uploads"
mkdir -p "Static/Images/uploads/license"
```

## Step 4: Security Configuration

### Hash Master Password
1. Run the application
2. Go to `/passwordhashing` endpoint
3. Hash the master password and update the database

### Update Email Configuration
Update email settings in `app.py` (lines 37-43) with your credentials:
```python
app.config["MAIL_USERNAME"] = "your-email@gmail.com"
app.config["MAIL_PASSWORD"] = "your-app-password"
```

## Step 5: Run the Application

```bash
# Using pipenv
pipenv shell
python app.py

# Or directly with python
python app.py
```

The application will run on `http://localhost:5000`

## Default Login Credentials

### Admin Login (`/adlogin`)
- Email: `admin@mrmotor.com`
- Password: `admin123`

### Master Login (`/master`)
- Master Key: `master123`
- Password: `master123`

### Employee Login (`/employee`)
- Employee ID: `EMP001`
- Password: `emp123`

## Application Features

1. **User Registration/Login** - `/register`, `/login`
2. **Car Browsing** - `/products`
3. **Admin Dashboard** - `/admindashboard`
4. **Car Upload** - `/caruploading`
5. **Test Drive Booking** - Available on car detail pages
6. **Work Allotment** - `/workallotment`

## Troubleshooting

### Common Issues:
1. **Database Connection Error**: Verify MySQL is running and credentials are correct
2. **Missing Dependencies**: Install all required packages listed above
3. **File Upload Issues**: Ensure upload directories exist with proper permissions
4. **Template Not Found**: Verify all HTML templates are in the `Templates/` directory

### File Structure Verification:
```
Mr Motor V2/
├── app.py
├── forms.py
├── Templates/
│   ├── index.html
│   ├── admin.html
│   └── [other HTML files]
├── Static/
│   ├── Images/
│   ├── Stylesheets/
│   └── scripts/
└── database_setup.sql
```
