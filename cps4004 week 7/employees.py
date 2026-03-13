import sqlite3
import os

conn=sqlite3.connect('company.db')
cur=conn.cursor()

cur.execute('''
CREATE TABLE IF NOT EXISTS employees(
employee_id REAL NOT NULL,
first_name TEXT NOT NULL,
last_name TEXT NOT NULL,
department_id REAL    
)
'''
)

cur.executemany(''' INSERT OR IGNORE INTO employees(employee_id, first_name, last_name, department_id)
VALUES(?, ?, ?, ?)
''',[
(156, 'Marvin', 'Miles', 10),
(32, 'Jane', 'Smith', 250),
(732, 'Emily', 'Davis', 'None'),
(321, 'Michel', 'Pitt', 5)
])

conn.commit()

cur.execute('SELECT first_name FROM employees  WHERE last_name = "Davis"')

results = cur.fetchall()
for row in results:
    print(row)

conn.close()