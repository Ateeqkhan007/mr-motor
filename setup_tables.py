import mysql.connector
import sys

# Database connection
try:
    conn = mysql.connector.connect(
        host="localhost",
        database="mr_motor", 
        user="root",
        password="root"  # Try empty password first (common default)
    )
    cursor = conn.cursor()
    print("✅ Connected to MySQL database successfully!")
    
    # Create tables
    tables = [
        """
        CREATE TABLE IF NOT EXISTS admin (
            id INT PRIMARY KEY AUTO_INCREMENT,
            admin_name VARCHAR(250),
            admin_email VARCHAR(250) UNIQUE,
            password VARCHAR(250)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS master (
            masterkey VARCHAR(500),
            name VARCHAR(250),
            password VARCHAR(500),
            admin VARCHAR(500)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS userdetails (
            id INT PRIMARY KEY AUTO_INCREMENT,
            username VARCHAR(250),
            user_email VARCHAR(250) UNIQUE,
            password VARCHAR(500),
            hint VARCHAR(250),
            hint_type VARCHAR(100)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS brand (
            id VARCHAR(50) PRIMARY KEY,
            brand_name VARCHAR(100)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS car_details (
            id VARCHAR(100) PRIMARY KEY,
            brand VARCHAR(100),
            imgpath VARCHAR(500),
            ontestride TINYINT DEFAULT 0,
            price DECIMAL(10,2),
            cubic_Capacity INT,
            cylinders_count INT,
            engine_model VARCHAR(100),
            fueltype VARCHAR(50),
            mileage DECIMAL(5,2),
            transmission VARCHAR(50),
            color VARCHAR(50),
            cartype VARCHAR(50),
            tank_capacity DECIMAL(5,2),
            modelyear VARCHAR(10),
            Carname VARCHAR(100),
            imagecount INT,
            extensions JSON,
            kmdriven INT,
            seats INT,
            doors INT,
            drivetype VARCHAR(50),
            registerationstate VARCHAR(100),
            registerationYear VARCHAR(10),
            userid INT DEFAULT 0,
            bymrm TINYINT DEFAULT 1
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS employee (
            emp_id VARCHAR(50) PRIMARY KEY,
            emp_name VARCHAR(250),
            emp_email VARCHAR(250),
            password VARCHAR(250),
            phone VARCHAR(20)
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS work_allotment (
            work_id INT PRIMARY KEY AUTO_INCREMENT,
            work_name VARCHAR(250),
            employee_id VARCHAR(50),
            work_discription TEXT,
            status BOOLEAN DEFAULT TRUE,
            Testride TINYINT DEFAULT 0,
            testride_id INT DEFAULT 0,
            allotment_date DATE
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS booktestrides (
            id INT PRIMARY KEY AUTO_INCREMENT,
            car_id VARCHAR(100),
            status BOOLEAN DEFAULT TRUE,
            user_id INT,
            doorno VARCHAR(50),
            street VARCHAR(250),
            locality VARCHAR(250),
            City VARCHAR(100),
            State VARCHAR(100),
            Driverlicence VARCHAR(50),
            bookingdate DATE,
            testridedate DATE,
            `img path` VARCHAR(500),
            Active TINYINT DEFAULT 0
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS usertestdrives (
            id INT PRIMARY KEY,
            car_id VARCHAR(100),
            user_id INT,
            doorNo VARCHAR(50),
            street VARCHAR(250),
            locality VARCHAR(250),
            city VARCHAR(100),
            state VARCHAR(100),
            driverLicence VARCHAR(50),
            bookingdate DATE,
            testridedate DATE,
            testride_id INT,
            `drivers license image path with name` VARCHAR(500)
        )
        """
    ]
    
    # Execute table creation
    for i, table_sql in enumerate(tables, 1):
        try:
            cursor.execute(table_sql)
            print(f"✅ Table {i} created successfully")
        except mysql.connector.Error as err:
            print(f"❌ Error creating table {i}: {err}")
    
    # Insert sample data
    sample_data = [
        "INSERT IGNORE INTO brand (id, brand_name) VALUES ('TOY', 'Toyota')",
        "INSERT IGNORE INTO brand (id, brand_name) VALUES ('HON', 'Honda')",
        "INSERT IGNORE INTO brand (id, brand_name) VALUES ('MAR', 'Maruti')",
        "INSERT IGNORE INTO brand (id, brand_name) VALUES ('HYU', 'Hyundai')",
        "INSERT IGNORE INTO brand (id, brand_name) VALUES ('BMW', 'BMW')",
        "INSERT IGNORE INTO admin (admin_name, admin_email, password) VALUES ('Admin User', 'admin@mrmotor.com', 'admin123')",
        "INSERT IGNORE INTO employee (emp_id, emp_name, emp_email, password, phone) VALUES ('EMP001', 'John Doe', 'john@mrmotor.com', 'emp123', '9876543210')"
    ]
    
    for data_sql in sample_data:
        try:
            cursor.execute(data_sql)
            print(f"✅ Sample data inserted")
        except mysql.connector.Error as err:
            print(f"⚠️ Sample data warning: {err}")
    
    conn.commit()
    print("\n🎉 Database setup completed successfully!")
    print("\nDefault login credentials:")
    print("Admin: admin@mrmotor.com / admin123")
    print("Employee: EMP001 / emp123")
    
except mysql.connector.Error as err:
    print(f"❌ Database error: {err}")
    print("\n💡 Make sure:")
    print("1. MySQL server is running")
    print("2. Database 'mr_motor' exists")
    print("3. Password in this script matches your MySQL root password")
    sys.exit(1)
    
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
        print("📝 Database connection closed")
