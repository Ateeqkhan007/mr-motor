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
    
    # Create purchases table
    create_purchases_table = """
    CREATE TABLE IF NOT EXISTS purchases (
        id INT PRIMARY KEY AUTO_INCREMENT,
        car_id VARCHAR(50) NOT NULL,
        buyer_user_id INT NOT NULL,
        seller_user_id INT NOT NULL,
        purchase_date DATETIME DEFAULT CURRENT_TIMESTAMP,
        total_amount DECIMAL(15,2) NOT NULL,
        payment_method VARCHAR(50) DEFAULT 'Cash',
        delivery_address TEXT,
        phone_number VARCHAR(15),
        status VARCHAR(20) DEFAULT 'Pending',
        notes TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    )
    """
    
    cursor.execute(create_purchases_table)
    print("✅ Created purchases table successfully!")
    
    # Create order_items table for detailed purchase information
    create_order_items_table = """
    CREATE TABLE IF NOT EXISTS order_items (
        id INT PRIMARY KEY AUTO_INCREMENT,
        purchase_id INT NOT NULL,
        item_description VARCHAR(255),
        quantity INT DEFAULT 1,
        unit_price DECIMAL(10,2),
        total_price DECIMAL(10,2),
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (purchase_id) REFERENCES purchases(id) ON DELETE CASCADE
    )
    """
    
    cursor.execute(create_order_items_table)
    print("✅ Created order_items table successfully!")
    
    conn.commit()
    print("✅ All tables created and committed successfully!")
    
except mysql.connector.Error as err:
    print(f"❌ Database error: {err}")
    sys.exit(1)
    
finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
        print("📝 Database connection closed")
