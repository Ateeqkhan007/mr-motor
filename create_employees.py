import mysql.connector
import sys
from passlib.hash import sha256_crypt

# Database connection
try:
    conn = mysql.connector.connect(
        host="localhost",
        database="mr_motor", 
        user="root",
        password="root"  # Update this to match your MySQL root password
    )
    cursor = conn.cursor()
    print("✅ Connected to MySQL database successfully!")
    
    # Create new employees with longer IDs and secure passwords
    employees = [
        {
            'emp_id': 'EMP20240001001',
            'emp_name': 'Alice Johnson',
            'emp_email': 'alice.johnson@mrmotor.com',
            'password': 'SecurePass123!',
            'phone': '9876543210'
        },
        {
            'emp_id': 'EMP20240001002',
            'emp_name': 'Bob Smith',
            'emp_email': 'bob.smith@mrmotor.com',
            'password': 'StrongPass456@',
            'phone': '9876543211'
        },
        {
            'emp_id': 'EMP20240001003',
            'emp_name': 'Carol Davis',
            'emp_email': 'carol.davis@mrmotor.com',
            'password': 'PowerPass789#',
            'phone': '9876543212'
        },
        {
            'emp_id': 'EMP20240001004',
            'emp_name': 'David Wilson',
            'emp_email': 'david.wilson@mrmotor.com',
            'password': 'SafePass321$',
            'phone': '9876543213'
        },
        {
            'emp_id': 'EMP20240001005',
            'emp_name': 'Emma Brown',
            'emp_email': 'emma.brown@mrmotor.com',
            'password': 'UltraPass654%',
            'phone': '9876543214'
        }
    ]
    
    # Insert employees
    insert_query = """
    INSERT INTO employee (emp_id, emp_name, emp_email, password, phone) 
    VALUES (%s, %s, %s, %s, %s)
    ON DUPLICATE KEY UPDATE
    emp_name = VALUES(emp_name),
    emp_email = VALUES(emp_email),
    password = VALUES(password),
    phone = VALUES(phone)
    """
    
    print("\n📝 Creating employees with secure passwords...")
    
    for emp in employees:
        try:
            # Hash the password for security
            hashed_password = sha256_crypt.hash(emp['password'])
            
            cursor.execute(insert_query, (
                emp['emp_id'],
                emp['emp_name'],
                emp['emp_email'],
                hashed_password,  # Store hashed password
                emp['phone']
            ))
            
            print(f"✅ Employee created: {emp['emp_id']} - {emp['emp_name']}")
            print(f"   📧 Email: {emp['emp_email']}")
            print(f"   🔑 Password: {emp['password']} (stored as hash)")
            print()
            
        except mysql.connector.Error as err:
            print(f"❌ Error creating employee {emp['emp_id']}: {err}")
    
    conn.commit()
    
    print("🎉 All employees created successfully!")
    print("\n📋 Employee Login Credentials:")
    print("=" * 60)
    for emp in employees:
        print(f"ID: {emp['emp_id']}")
        print(f"Password: {emp['password']}")
        print(f"Email: {emp['emp_email']}")
        print("-" * 40)
    
    # Verify employees were created
    cursor.execute("SELECT COUNT(*) FROM employee")
    count = cursor.fetchone()[0]
    print(f"\n📊 Total employees in database: {count}")
    
except mysql.connector.Error as err:
    print(f"❌ Database error: {err}")
    sys.exit(1)
    
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
        print("📝 Database connection closed")
