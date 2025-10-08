import mysql.connector
import sys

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
    
    # Fix the price column to handle larger values
    alter_queries = [
        "ALTER TABLE car_details MODIFY COLUMN price DECIMAL(15,2)",
        "ALTER TABLE car_details MODIFY COLUMN mileage DECIMAL(8,2)",
        "ALTER TABLE car_details MODIFY COLUMN tank_capacity DECIMAL(8,2)"
    ]
    
    for query in alter_queries:
        try:
            cursor.execute(query)
            print(f"✅ Column updated: {query.split('COLUMN')[1].split()[0]}")
        except mysql.connector.Error as err:
            print(f"⚠️ Warning: {err}")
    
    conn.commit()
    print("\n🎉 Price column fixed! Now supports values up to 9,999,999,999,999.99")
    
except mysql.connector.Error as err:
    print(f"❌ Database error: {err}")
    sys.exit(1)
    
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
        print("📝 Database connection closed")
