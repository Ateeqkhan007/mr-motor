# Starting MySQL and Mr. Motor Application

## Step 1: Start MySQL Service

### Option A: Using Windows Services
1. Press `Win + R`, type `services.msc`, press Enter
2. Look for "MySQL" service (might be named "MySQL94" or "MySQL Server")
3. Right-click → Start

### Option B: Using Command Prompt (Run as Administrator)
```cmd
net start mysql94
```
or
```cmd
net start "MySQL Server"
```

### Option C: Using MySQL Workbench
1. Open MySQL Workbench
2. Click on your server connection
3. Start the server if it shows as stopped

## Step 2: Verify MySQL is Running

Open Command Prompt and run:
```cmd
netstat -an | findstr 3306
```
You should see: `TCP    0.0.0.0:3306           0.0.0.0:0              LISTENING`

## Step 3: Run the Application

Once MySQL is running:
```cmd
cd "C:\Users\ateeq\Documents\Mr Motor V2"
python app.py
```

## Step 4: Access the Application

Open your browser and go to: `http://localhost:5000`

## Default Login Credentials

**Admin Login** (`/adlogin`):
- Email: `admin@mrmotor.com`
- Password: `admin123`

**User Registration** (`/register`):
- Create a new user account

## Troubleshooting

If you get connection errors:
1. Make sure MySQL service is running
2. Check if port 3306 is available
3. Verify the database password in `app.py` matches your MySQL setup

## Application Features to Test

1. **Home Page** - `/` or `/home`
2. **User Registration** - `/register`
3. **User Login** - `/login`
4. **Admin Login** - `/adlogin`
5. **Browse Cars** - `/products`
6. **Admin Dashboard** - `/admindashboard` (after admin login)
