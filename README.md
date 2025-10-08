# 🚗 Mr. Motor - Car Marketplace Platform

A comprehensive car marketplace platform built with Flask, MySQL, and modern web technologies. Buy, sell, and schedule test drives for pre-owned vehicles with an intuitive user interface.

## ✨ Features

### User Features
- **Browse Cars**: View available cars with detailed specifications and images
- **Buy Cars**: Direct purchase with integrated checkout and payment processing
- **Test Drive Booking**: Schedule test drives with preferred dates
- **Order History**: Track all purchases in a dedicated orders page
- **Sell Cars**: List your vehicles for sale with image uploads
- **User Authentication**: Secure login and registration system

### Admin Features
- **Admin Dashboard**: Comprehensive control panel
- **User Management**: View and manage registered users
- **Employee Management**: Manage employee accounts and assignments
- **Work Allotment**: Assign tasks and test drive responsibilities to employees
- **Finance Tracking**: Monitor transactions and financial data

### Employee Features
- **Employee Dashboard**: View assigned tasks and test rides
- **Test Ride Management**: Access customer details and bookings
- **Work Tracking**: Manage assigned responsibilities

## 🛠️ Technology Stack

- **Backend**: Python Flask
- **Database**: MySQL
- **Frontend**: HTML5, CSS3, JavaScript
- **Authentication**: Flask Sessions
- **File Upload**: Flask file handling
- **Styling**: Custom CSS with modern design

## 📋 Prerequisites

- Python 3.8 or higher
- MySQL Server 8.0 or higher
- pip (Python package manager)

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/mr-motor-v2.git
cd mr-motor-v2
```

### 2. Create Virtual Environment
```bash
python -m venv venv
```

### 3. Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure MySQL Database
1. Create a MySQL database named `mr_motor`
2. Update database credentials in `app.py`:
```python
conn = mysql.connector.connect(
    host="localhost",
    user="your_username",
    password="your_password",
    database="mr_motor"
)
```

### 6. Initialize Database
Run the database setup script:
```bash
mysql -u your_username -p mr_motor < database_setup.sql
```

### 7. Create Upload Directories
```bash
mkdir -p "Static/Images/uploads"
mkdir -p "Static/Images/uploads/license"
```

## ▶️ Running the Application

```bash
python app.py
```

The application will start on `http://localhost:9000`

## 📁 Project Structure

```
Mr Motor V2/
├── app.py                  # Main Flask application
├── database_setup.sql      # Database schema
├── requirements.txt        # Python dependencies
├── .gitignore             # Git ignore rules
├── Static/                # Static files
│   ├── css/              # Stylesheets
│   ├── Images/           # Images and uploads
│   └── scripts/          # JavaScript files
└── Templates/            # HTML templates
    ├── index.html        # Base template
    ├── home.html         # Homepage
    ├── products.html     # Car listings
    ├── checkout.html     # Purchase checkout
    ├── my_orders.html    # Order history
    └── ...               # Other templates
```

## 🔐 Default Credentials

### Admin
- **Username**: `admin`
- **Password**: Configure during setup

### Test User
- Create new accounts via the registration page

## 🌟 Key Functionalities

### Car Purchase Flow
1. Browse available cars on products page
2. Click "Buy Now" on desired vehicle
3. Fill checkout form with delivery details
4. Complete purchase
5. View order in "My Orders" section

### Test Drive Flow
1. Browse cars on test drive listing
2. Select "Book Test Drive"
3. Choose preferred date and upload license
4. Admin assigns employee for test ride
5. Employee conducts test drive

### Selling Cars
1. Navigate to "Sell Cars" from profile menu
2. Fill car details form with specifications
3. Upload car images
4. Submit listing
5. Car appears in marketplace

## 🔧 Configuration

### Database Settings
Edit `app.py` to configure database connection:
- Host
- Username
- Password
- Database name

### Upload Paths
Update upload paths in `app.py` if needed:
```python
path = "C:/Users/ateeq/Documents/Mr Motor V2/Static/Images/uploads/license"
```

## 📝 Database Schema

### Main Tables
- **userdetails**: User account information
- **car_details**: Vehicle listings and specifications
- **purchases**: Purchase records and order history
- **booktestrides**: Test drive bookings
- **work_allotment**: Employee task assignments
- **employee**: Employee accounts
- **admin**: Administrator accounts

## 🎨 UI/UX Features

- Modern, clean interface with Inter font
- Responsive design for mobile and desktop
- Smooth animations and transitions
- Professional checkout and success pages
- Intuitive navigation with user profile dropdown

## 🐛 Known Issues

- Ensure MySQL service is running before starting the application
- Update file upload paths based on your system
- Check database credentials are correct

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is proprietary software. All rights reserved.

## 👨‍💻 Developer

Developed with ❤️ for modern car marketplace solutions.

## 📞 Support

For issues and questions, please create an issue in the GitHub repository.

---

**Note**: This is a educational/portfolio project demonstrating full-stack web development with Flask and MySQL.
