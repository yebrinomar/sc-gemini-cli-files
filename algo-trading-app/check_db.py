import sqlite3

def check():
    conn = sqlite3.connect("trading.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM orders")
    rows = cursor.fetchall()
    
    print(f"{'Order ID':<20} | {'Symbol':<10} | {'Side':<5} | {'Status':<10}")
    print("-" * 55)
    for row in rows:
        print(f"{row[0]:<20} | {row[1]:<10} | {row[2]:<5} | {row[5]:<10}")
    
    conn.close()

if __name__ == "__main__":
    check()
