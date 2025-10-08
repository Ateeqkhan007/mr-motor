# Quick Start Guide for Mr. Motor Application

## Prerequisites Check
- ✅ Python dependencies installed
- ✅ Database schema created
- ⚠️ MySQL server needs to be started

## Step 1: Start MySQL Server

### Option A: Using Services (Recommended)
1. Press `Win + R`, type `services.msc`, press Enter
2. Find "MySQL" service (might be named "MySQL80" or similar)
3. Right-click → Start

### Option B: Using Command Line (Run as Administrator)
```powershell
# Try these commands one by one:
net start mysql
# or
net start mysql80
# or
net start "MySQL Server"
```

### Option C: Using MySQL Workbench
1. Open MySQL Workbench
2. Start the server from the interface

## Step 2: Create Database and Tables

Once MySQL is running, execute the database setup:

```bash
# In MySQL Command Line or Workbench, run:
mysql -u root -p < database_setup.sql
```

Or copy and paste the SQL from `database_setup.sql` into MySQL Workbench.

## Step 3: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Step 4: Test the Application

### Default Login Credentials:

**Admin Login** (`/adlogin`):
- Email: `admin@mrmotor.com`
- Password: `admin123`

**User Registration** (`/register`):
- Create a new user account

**Browse Cars** (`/products`):
- View available cars

## Troubleshooting

### MySQL Connection Issues:
1. Verify MySQL is running: Check Windows Services
2. Check password in `app.py` line 57: `password="Clobus@1t"`
3. Ensure database `mr_motor` exists

### Import Errors:
- Some optional packages (twilio, sendgrid) are commented out
- Core functionality works without them

### File Upload Issues:
- Ensure `Static/Images/uploads/` directory exists
- Check file permissions

## Next Steps After Setup:
1. Access admin panel to upload cars
2. Create user accounts for testing
3. Test car browsing and booking features
4. Configure email settings if needed
