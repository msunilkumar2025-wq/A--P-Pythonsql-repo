import mysql.connector

conn = mysql.connector.connect(
    user="root",
    password="Sunil@7577",   
    host="localhost",
    port=3306,         
    database="gietu"        
)

if conn.is_connected():
    print("Connected to MySQL successfully!")

    cursor = conn.cursor()
    cursor.execute("SHOW DATABASES")

    databases = cursor.fetchall()
    
    print("Available databases:")
    for db in databases:
        print(f" - {db[0]}")

    #Show all data from the giet table.
    cursor.execute("SELECT * FROM giet")
    for row in cursor.fetchall():
         print(row)

    # Display only the name column.
    cursor.execute("select name from giet")
    for row in cursor.fetchall():
        print(row[0])

    # Display name and address of all employees.
cursor = conn.cursor()
cursor.execute("SELECT name, address FROM giet")
for row in cursor.fetchall():
    print(f"Name: {row[0]}, Address: {row[1]}")
cursor.close()
conn.close()

    # Show roll and salary of all employees.
cursor = conn.cursor()
cursor.execute("SELECT roll, salary FROM giet")
for row in cursor.fetchall():
        print(f"Roll: {row[0]}, Salary: {row[1]}")
cursor.close()

    # Display all employees whose name is 'aman'
cursor = conn.cursor()
cursor.execute("SELECT * FROM giet WHERE name = 'aman'")
for row in cursor.fetchall():
        print(row)
cursor.close()

# Show employees who live in 'delhi'
cursor = conn.cursor()
cursor.execute("SELECT * FROM giet WHERE address = 'delhi'")
for row in cursor.fetchall():
    print(row)
cursor.close()


 #Display all employees whose gender is 'M'
cursor = conn.cursor()
cursor.execute("SELECT * FROM giet WHERE gender = 'M'")
for row in cursor.fetchall():
    print(row)
cursor.close()

#Show employees whose designation is 'doctor'
cursor = conn.cursor()
cursor.execute("SELECT * FROM giet WHERE design= 'doctor'")
for row in cursor.fetchall():
    print(row)
cursor.close()

 #Display employees having salary 15000.
cursor = conn.cursor()
cursor.execute("SELECT * FROM giet WHERE salary = 15000")
for row in cursor.fetchall():
   print(row)
cursor.close()

#Show employees with salary greater than 20000.
cursor = conn.cursor()
cursor.execute("SELECT * FROM giet WHERE salary > 20000")
for row in cursor.fetchall():
    print(row)
cursor.close()

# Display employees with salary less than 30000.
cursor = conn.cursor()
cursor.execute("SELECT * FROM giet WHERE salary < 30000")
for row in cursor.fetchall():
    print(row)
cursor.close()

# Show employees who are male AND have salary > 20000.
cursor = conn.cursor()
cursor.execute("SELECT * FROM giet WHERE gender = 'M' AND salary > 20000")
for row in cursor.fetchall():
    print(row)
cursor.close()

# Display employees who are female OR live in 'raipur'
cursor = conn.cursor()
cursor.execute("SELECT * FROM giet WHERE gender = 'F' OR address = 'raipur'")
for row in cursor.fetchall():
    print(row)
cursor.close()

#Show employees whose name starts with 'a'
cursor = conn.cursor()
cursor.execute("SELECT * FROM giet WHERE name LIKE 'a%'")
for row in cursor.fetchall():
    print(row)
cursor.close()

# Display employees whose name ends with 'h'
cursor = conn.cursor()
cursor.execute("SELECT * FROM giet WHERE name LIKE '%h'")
for row in cursor.fetchall():
    print(row)
cursor.close()

# Show employees whose address contains 'pur'
cursor = conn.cursor()
cursor.execute("SELECT * FROM giet WHERE address LIKE '%pur%'")
for row in cursor.fetchall():
    print(row)
cursor.close()


# Display all employees sorted by name in ascending order.
cursor = conn.cursor()
cursor.execute("SELECT * FROM giet ORDER BY name ASC")
for row in cursor.fetchall():
    print(row)
cursor.close()



# Show all employees sorted by salary in descending order.
cursor = conn.cursor()
cursor.execute("SELECT * FROM giet ORDER BY salary DESC")
for row in cursor.fetchall():
    print(row)
cursor.close()




# Count total number of employees in the table.
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM giet")
total_employees = cursor.fetchone()[0]
print(f"Total employees: {total_employees}")
cursor.close()


# Count number of employees whose gender is 'M'
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM giet WHERE gender = 'M'")
male_employees = cursor.fetchone()[0]
print(f"Male employees: {male_employees}")
cursor.close()