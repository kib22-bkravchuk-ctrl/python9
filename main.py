import psycopg2
import time
from tabulate import tabulate

def get_connection():
    while True:
        try:
            conn = psycopg2.connect(
                host="db",
                database="hr_department",
                user="user",
                password="password"
            )
            return conn
        except psycopg2.OperationalError:
            time.sleep(2)

def execute_query(conn, query, params=None):
    with conn.cursor() as cursor:
        cursor.execute(query, params)
        conn.commit()

def fetch_and_print(conn, query, title, params=None):
    with conn.cursor() as cursor:
        cursor.execute(query, params)
        headers = [desc[0] for desc in cursor.description]
        result = cursor.fetchall()
        print(f"\n--- {title} ---")
        print(tabulate(result, headers=headers, tablefmt="grid"))

def create_schema(conn):
    commands = [
        """DROP TABLE IF EXISTS project_execution, projects, employees, positions, departments CASCADE;""",
        
        """CREATE TABLE departments (
            dept_id SERIAL PRIMARY KEY,
            dept_name VARCHAR(100) NOT NULL,
            phone VARCHAR(20),
            room_number INT CHECK (room_number BETWEEN 701 AND 710)
        );""",

        """CREATE TABLE positions (
            pos_id SERIAL PRIMARY KEY,
            pos_title VARCHAR(100) NOT NULL,
            base_salary NUMERIC(10, 2) NOT NULL,
            bonus_percent NUMERIC(5, 2) DEFAULT 0
        );""",

        """CREATE TABLE projects (
            project_id SERIAL PRIMARY KEY,
            project_name VARCHAR(100) NOT NULL,
            deadline DATE,
            budget NUMERIC(12, 2)
        );""",

        """CREATE TABLE employees (
            emp_id SERIAL PRIMARY KEY,
            lastname VARCHAR(50) NOT NULL,
            firstname VARCHAR(50) NOT NULL,
            middlename VARCHAR(50),
            address VARCHAR(200),
            phone VARCHAR(20),
            education VARCHAR(20) CHECK (education IN ('Special', 'Secondary', 'Higher')),
            dept_id INT REFERENCES departments(dept_id),
            pos_id INT REFERENCES positions(pos_id)
        );""",

        """CREATE TABLE project_execution (
            exec_id SERIAL PRIMARY KEY,
            project_id INT REFERENCES projects(project_id),
            dept_id INT REFERENCES departments(dept_id),
            start_date DATE
        );"""
    ]
    
    for command in commands:
        execute_query(conn, command)

def populate_data(conn):
    depts = [
        (1, 'Programming', '(555) 101-1111', 701),
        (2, 'Design', '(555) 101-2222', 702),
        (3, 'IT Support', '(555) 101-3333', 703)
    ]
    
    positions = [
        (1, 'Engineer', 1800.00, 10.0),
        (2, 'Editor', 1500.00, 5.0),
        (3, 'Programmer', 2500.00, 15.0),
        (4, 'Senior Programmer', 3200.00, 20.0),
        (5, 'UI Designer', 2100.00, 12.0)
    ]
    
    projects = [
        (101, 'Website Redesign', '2023-12-31', 50000.00),
        (102, 'Mobile App', '2024-03-15', 120000.00),
        (103, 'Database Migration', '2023-11-20', 30000.00),
        (104, 'Internal Audit', '2023-10-30', 5000.00),
        (105, 'Cloud Setup', '2024-01-15', 45000.00),
        (106, 'Security Patching', '2023-12-01', 10000.00),
        (107, 'API Integration', '2024-02-20', 25000.00),
        (108, 'Legacy Cleanup', '2024-04-01', 15000.00)
    ]
    
    employees = [
        ('Kovalenko', 'Ivan', 'Petrovych', 'Kyiv, Shevchenka St, 10', '(050) 111-2233', 'Higher', 1, 3),
        ('Bondar', 'Olena', 'Ivanivna', 'Lviv, Franka St, 5', '(067) 222-3344', 'Higher', 1, 4),
        ('Melnyk', 'Andrii', 'Vasyliovych', 'Odesa, Deribasivska St, 1', '(063) 333-4455', 'Special', 3, 1),
        ('Shevchenko', 'Maria', 'Oleksandrivna', 'Kharkiv, Sumska St, 12', '(097) 444-5566', 'Higher', 2, 5),
        ('Boyko', 'Serhii', 'Mykolayovych', 'Dnipro, Yavornytskoho Pr, 55', '(050) 555-6677', 'Secondary', 3, 1),
        ('Tkachenko', 'Natalia', 'Viktorivna', 'Kyiv, Lesi Ukrainky Blvd, 20', '(093) 666-7788', 'Higher', 1, 3),
        ('Kravchenko', 'Dmytro', 'Yuriiovych', 'Poltava, Sobornosti St, 33', '(066) 777-8899', 'Special', 2, 2),
        ('Oliinyk', 'Iryna', 'Volodymyrivna', 'Vinnytsia, Pyrohova St, 8', '(098) 888-9900', 'Higher', 2, 5),
        ('Lysenko', 'Oleh', 'Anatoliyovych', 'Chernihiv, Myru Pr, 100', '(050) 999-0011', 'Secondary', 3, 1),
        ('Rudenko', 'Svitlana', 'Borysivna', 'Zhytomyr, Kyivska St, 15', '(067) 000-1122', 'Higher', 1, 3),
        ('Savchenko', 'Pavlo', 'Hryhorovych', 'Sumy, Kharkivska St, 7', '(063) 111-2233', 'Higher', 1, 4),
        ('Moroz', 'Kateryna', 'Stanislavivna', 'Rivne, Soborna St, 9', '(097) 222-3344', 'Special', 2, 2),
        ('Petrenko', 'Yaroslav', 'Mychailovych', 'Ternopil, Ruska St, 4', '(050) 333-4455', 'Higher', 3, 1),
        ('Polishchuk', 'Viktoria', 'Ihorivna', 'Lutsk, Voli Pr, 2', '(093) 444-5566', 'Special', 1, 3),
        ('Havryliuk', 'Roman', 'Serhiyovych', 'Ivano-Frankivsk, Mazepy St, 1', '(066) 555-6677', 'Higher', 2, 5),
        ('Symonenko', 'Anna', 'Vitaliivna', 'Cherkasy, Shevchenka Blvd, 11', '(098) 666-7788', 'Secondary', 3, 1),
        ('Kozak', 'Taras', 'Romanovych', 'Khmelnytskyi, Podilska St, 22', '(050) 777-8899', 'Higher', 1, 3)
    ]

    proj_exec = [
        (101, 2, '2023-01-10'),
        (102, 1, '2023-02-15'),
        (103, 3, '2023-03-20'),
        (104, 3, '2023-04-01'),
        (105, 1, '2023-05-10'),
        (106, 3, '2023-06-01'),
        (107, 1, '2023-07-15'),
        (108, 2, '2023-08-01')
    ]

    with conn.cursor() as cursor:
        cursor.executemany("INSERT INTO departments (dept_id, dept_name, phone, room_number) VALUES (%s, %s, %s, %s)", depts)
        cursor.executemany("INSERT INTO positions (pos_id, pos_title, base_salary, bonus_percent) VALUES (%s, %s, %s, %s)", positions)
        cursor.executemany("INSERT INTO projects (project_id, project_name, deadline, budget) VALUES (%s, %s, %s, %s)", projects)
        cursor.executemany("INSERT INTO employees (lastname, firstname, middlename, address, phone, education, dept_id, pos_id) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)", employees)
        cursor.executemany("INSERT INTO project_execution (project_id, dept_id, start_date) VALUES (%s, %s, %s)", proj_exec)
        conn.commit()

def run_tasks(conn):
    fetch_and_print(conn, "SELECT * FROM departments", "All Departments Table")
    fetch_and_print(conn, "SELECT * FROM employees LIMIT 5", "Employees Table (First 5)")

    q1 = """
    SELECT e.lastname, e.firstname, p.base_salary 
    FROM employees e 
    JOIN positions p ON e.pos_id = p.pos_id 
    WHERE p.base_salary > 2000 
    ORDER BY e.lastname ASC;
    """
    fetch_and_print(conn, q1, "1. Employees with Salary > 2000 (Sorted)")

    q2 = """
    SELECT d.dept_name, AVG(p.base_salary) as average_salary
    FROM employees e
    JOIN departments d ON e.dept_id = d.dept_id
    JOIN positions p ON e.pos_id = p.pos_id
    GROUP BY d.dept_name;
    """
    fetch_and_print(conn, q2, "2. Average Salary per Department")

    target_dept_id = 1
    q3 = """
    SELECT p.project_name, d.dept_name, pe.start_date
    FROM project_execution pe
    JOIN projects p ON pe.project_id = p.project_id
    JOIN departments d ON pe.dept_id = d.dept_id
    WHERE pe.dept_id = %s;
    """
    fetch_and_print(conn, q3, f"3. Projects in Department ID {target_dept_id}", (target_dept_id,))

    q4 = """
    SELECT d.dept_name, COUNT(e.emp_id) as employee_count
    FROM employees e
    JOIN departments d ON e.dept_id = d.dept_id
    GROUP BY d.dept_name;
    """
    fetch_and_print(conn, q4, "4. Employee Count per Department")

    q5 = """
    SELECT e.lastname, p.base_salary, p.bonus_percent, 
           (p.base_salary * p.bonus_percent / 100) as bonus_amount
    FROM employees e
    JOIN positions p ON e.pos_id = p.pos_id;
    """
    fetch_and_print(conn, q5, "5. Calculated Bonus for Each Employee")

    q6 = """
    SELECT d.dept_name,
           COUNT(e.emp_id) FILTER (WHERE e.education = 'Special') as special_edu,
           COUNT(e.emp_id) FILTER (WHERE e.education = 'Secondary') as secondary_edu,
           COUNT(e.emp_id) FILTER (WHERE e.education = 'Higher') as higher_edu
    FROM employees e
    JOIN departments d ON e.dept_id = d.dept_id
    GROUP BY d.dept_name;
    """
    fetch_and_print(conn, q6, "6. Education Stats by Department (Cross-tab)")

if __name__ == "__main__":
    connection = get_connection()
    if connection:
        print("Connected to Database.")
        create_schema(connection)
        print("Schema Created.")
        populate_data(connection)
        print("Data Populated.")
        run_tasks(connection)
        connection.close()