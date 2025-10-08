import mysql.connector
import getpass

print("Testing MySQL connection...")
print("Please enter your MySQL root password when prompted.")

# Common passwords to try
common_passwords = ["", "root", "password", "admin", "123456"]

for pwd in common_passwords:
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password=pwd
        )
        print(f"✅ Connected successfully with password: '{pwd}'")
        
        # Test if mr_motor database exists
        cursor = conn.cursor()
        cursor.execute("SHOW DATABASES LIKE 'mr_motor'")
        result = cursor.fetchone()
        
        if result:
            print("✅ Database 'mr_motor' exists")
        else:
            print("⚠️ Database 'mr_motor' not found")
            
        cursor.close()
        conn.close()
        
        print(f"\n🔧 Update your app.py with this password:")
        print(f'password="{pwd}"')
        break
        
    except mysql.connector.Error as err:
        if pwd == common_passwords[-1]:  # Last attempt
            print(f"❌ All common passwords failed. Error: {err}")
            print("\n💡 Please manually enter your MySQL root password:")
            manual_pwd = getpass.getpass("MySQL root password: ")
            
            try:
                conn = mysql.connector.connect(
                    host="localhost",
                    user="root", 
                    password=manual_pwd
                )
                print("✅ Connected successfully!")
                print(f"\n🔧 Update your app.py with this password:")
                print(f'password="{manual_pwd}"')
                conn.close()
                break
            except mysql.connector.Error as err2:
                print(f"❌ Connection failed: {err2}")
        continue
