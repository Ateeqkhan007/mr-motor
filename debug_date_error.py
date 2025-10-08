import mysql.connector
import sys

# Database connection
try:
    conn = mysql.connector.connect(
        host="localhost",
        database="mr_motor", 
        user="root",
        password="root"
    )
    cursor = conn.cursor()
    print("✅ Connected to MySQL database successfully!")
    
    # Check the structure of booktestrides table
    cursor.execute("DESCRIBE booktestrides")
    columns = cursor.fetchall()
    
    print("\n📋 booktestrides table structure:")
    print("-" * 50)
    for col in columns:
        print(f"{col[0]:<20} | {col[1]:<15} | {col[2]:<5} | {col[3]:<5}")
    
    # Check for any existing data that might be causing issues
    cursor.execute("SELECT * FROM booktestrides LIMIT 5")
    existing_data = cursor.fetchall()
    
    print(f"\n📊 Sample data in booktestrides ({len(existing_data)} rows):")
    print("-" * 50)
    for row in existing_data:
        print(row)
    
    # Test a simple insert with proper date format
    print("\n🧪 Testing date insert...")
    test_query = """
    INSERT INTO booktestrides 
    (id, car_id, status, user_id, doorno, street, locality, City, State, Driverlicence, bookingdate, testridedate, `img path`, Active) 
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    
    test_data = [
        99999, 'TEST001', 1, 1, '123', 'Test St', 'Test Locality', 
        'Test City', 'Test State', 'TEST123', '2025-09-03', '2025-09-04', 
        '/test/path', 0
    ]
    
    try:
        cursor.execute(test_query, test_data)
        print("✅ Test insert successful!")
        # Rollback the test insert
        conn.rollback()
    except mysql.connector.Error as err:
        print(f"❌ Test insert failed: {err}")
        print(f"Error code: {err.errno}")
        print(f"SQL State: {err.sqlstate}")
    
except mysql.connector.Error as err:
    print(f"❌ Database error: {err}")
    sys.exit(1)
    
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
        print("📝 Database connection closed")
