"""
School Peer Help Desk
----------------------
Students post academic problems; other students volunteer to help.
Run schema.sql in MySQL first, then update DB_CONFIG below and run this file.
"""

import mysql.connector
from mysql.connector import Error
from getpass import getpass

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Pritheesh@10',   # change this
    'database': 'school_help_desk'
}

current_user = None  # holds the logged-in student's row as a dict


def get_connection():
    try:
        return mysql.connector.connect(**DB_CONFIG)
    except Error as e:
        print(f"Database connection failed: {e}")
        return None


def register_student(conn):
    print("\n--- Register New Student ---")
    name = input("Full Name: ").strip()
    student_class = input("Class (e.g., 9-B): ").strip()
    email = input("Email: ").strip()
    password = getpass("Password: ")
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO students (name, class, email, password) VALUES (%s,%s,%s,%s)",
            (name, student_class, email, password)
        )
        conn.commit()
        print(f"Registered! Your student ID is {cursor.lastrowid}. Please log in.")
    except Error as e:
        print(f"Registration failed: {e}")
    finally:
        cursor.close()


def login_student(conn):
    global current_user
    print("\n--- Login ---")
    email = input("Email: ").strip()
    password = getpass("Password: ")
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students WHERE email=%s AND password=%s", (email, password))
    user = cursor.fetchone()
    cursor.close()
    if user:
        current_user = user
        print(f"Welcome, {user['name']}!")
    else:
        print("Invalid email or password.")


def list_categories(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT category_id, category_name FROM categories ORDER BY category_name")
    rows = cursor.fetchall()
    cursor.close()
    for cid, cname in rows:
        print(f"  {cid}. {cname}")
    return rows


def select_category(conn):
    rows = list_categories(conn)
    choice = input("Select category ID, or type a new subject name: ").strip()
    if choice.isdigit() and any(str(r[0]) == choice for r in rows):
        return int(choice)
    if choice:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO categories (category_name) VALUES (%s)", (choice,))
        conn.commit()
        new_id = cursor.lastrowid
        cursor.close()
        print(f"New subject '{choice}' added.")
        return new_id
    print("Invalid input, defaulting to first category.")
    return rows[0][0] if rows else None


def create_problem(conn):
    if not current_user:
        print("Please login first.")
        return
    print("\n--- Post a New Problem ---")
    title = input("Problem Title (e.g., 'Don't understand Binary Trees'): ").strip()
    description = input("Describe your problem: ").strip()
    category_id = select_category(conn)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO problems (student_id, category_id, title, description, status) "
        "VALUES (%s,%s,%s,%s,'Unsolved')",
        (current_user['student_id'], category_id, title, description)
    )
    conn.commit()
    print(f"Problem posted! ID: {cursor.lastrowid}")
    cursor.close()


def search_problems(conn):
    print("\n--- Search Problems ---")
    keyword = input("Keyword or subject (leave blank to show all): ").strip()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT p.problem_id, p.title, p.description, p.status, c.category_name,
               s.name AS posted_by, p.created_at
        FROM problems p
        JOIN categories c ON p.category_id = c.category_id
        JOIN students s ON p.student_id = s.student_id
        WHERE p.title LIKE %s OR p.description LIKE %s OR c.category_name LIKE %s
        ORDER BY p.created_at DESC
    """
    like = f"%{keyword}%"
    cursor.execute(query, (like, like, like))
    results = cursor.fetchall()
    cursor.close()
    if not results:
        print("No problems found.")
        return
    for r in results:
        print(f"\n[{r['problem_id']}] {r['title']} ({r['category_name']}) - {r['status']}")
        print(f"   By: {r['posted_by']} | Posted: {r['created_at']}")
        print(f"   {r['description']}")


def volunteer_to_help(conn):
    if not current_user:
        print("Please login first.")
        return
    print("\n--- Volunteer to Help ---")
    problem_id = input("Problem ID you want to help with: ").strip()
    if not problem_id.isdigit():
        print("Invalid ID.")
        return
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM problems WHERE problem_id=%s", (problem_id,))
    problem = cursor.fetchone()
    cursor.close()
    if not problem:
        print("Problem not found.")
        return
    if problem['status'] == 'Solved':
        print("This problem is already solved.")
        return
    message = input("Message to the student (e.g., 'I can help'): ").strip()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO volunteers (problem_id, student_id, message) VALUES (%s,%s,%s)",
        (problem_id, current_user['student_id'], message)
    )
    conn.commit()
    cursor.close()
    print("You have volunteered! The student will see your message.")


def view_volunteers(conn):
    if not current_user:
        print("Please login first.")
        return
    problem_id = input("Your Problem ID to view volunteers: ").strip()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM problems WHERE problem_id=%s AND student_id=%s",
                    (problem_id, current_user['student_id']))
    problem = cursor.fetchone()
    if not problem:
        print("Problem not found or not yours.")
        cursor.close()
        return
    cursor.execute("""
        SELECT v.volunteer_id, v.message, v.volunteered_at, s.name, s.student_id
        FROM volunteers v JOIN students s ON v.student_id = s.student_id
        WHERE v.problem_id=%s ORDER BY v.volunteered_at
    """, (problem_id,))
    vols = cursor.fetchall()
    cursor.close()
    if not vols:
        print("No volunteers yet.")
        return
    for v in vols:
        print(f"  [{v['volunteer_id']}] {v['name']} (ID:{v['student_id']}): "
              f"{v['message']}  ({v['volunteered_at']})")


def mark_solved_and_rate(conn):
    if not current_user:
        print("Please login first.")
        return
    problem_id = input("Your Problem ID to mark as solved: ").strip()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM problems WHERE problem_id=%s AND student_id=%s",
                    (problem_id, current_user['student_id']))
    problem = cursor.fetchone()
    cursor.close()
    if not problem:
        print("Problem not found or not yours.")
        return
    if problem['status'] == 'Solved':
        print("Already marked solved.")
        return

    view_volunteers(conn)
    helper_id = input("Student ID of whoever helped you: ").strip()
    if not helper_id.isdigit():
        print("Invalid ID.")
        return
    rating = input("Rate the help (1-5): ").strip()
    feedback = input("Feedback (optional): ").strip()
    try:
        rating_val = int(rating)
        if not (1 <= rating_val <= 5):
            raise ValueError
    except ValueError:
        print("Invalid rating, defaulting to 5.")
        rating_val = 5

    cursor = conn.cursor()
    cursor.execute("UPDATE problems SET status='Solved' WHERE problem_id=%s", (problem_id,))
    cursor.execute(
        "INSERT INTO ratings (problem_id, helper_student_id, rating, feedback) VALUES (%s,%s,%s,%s)",
        (problem_id, helper_id, rating_val, feedback)
    )
    conn.commit()
    cursor.close()
    print("Marked solved and rating submitted. Thanks!")


def track_problems(conn):
    if not current_user:
        print("Please login first.")
        return
    print("\n1. My Posted Problems   2. Problems I Volunteered For")
    choice = input("Choose: ").strip()
    cursor = conn.cursor(dictionary=True)
    if choice == '1':
        cursor.execute("""
            SELECT problem_id, title, status, created_at FROM problems
            WHERE student_id=%s ORDER BY created_at DESC
        """, (current_user['student_id'],))
    else:
        cursor.execute("""
            SELECT DISTINCT p.problem_id, p.title, p.status, p.created_at
            FROM problems p JOIN volunteers v ON p.problem_id = v.problem_id
            WHERE v.student_id=%s ORDER BY p.created_at DESC
        """, (current_user['student_id'],))
    rows = cursor.fetchall()
    cursor.close()
    if not rows:
        print("No records found.")
        return
    for r in rows:
        print(f"[{r['problem_id']}] {r['title']} - {r['status']} (Posted: {r['created_at']})")


def view_helper_ratings(conn):
    print("\n--- Top Helpers (by Average Rating) ---")
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT s.name, COUNT(r.rating_id) AS times_helped, ROUND(AVG(r.rating),2) AS avg_rating
        FROM ratings r JOIN students s ON r.helper_student_id = s.student_id
        GROUP BY r.helper_student_id ORDER BY avg_rating DESC, times_helped DESC
    """)
    rows = cursor.fetchall()
    cursor.close()
    if not rows:
        print("No ratings yet.")
        return
    for r in rows:
        print(f"  {r['name']}: {r['avg_rating']}/5  ({r['times_helped']} times helped)")


def main_menu():
    conn = get_connection()
    if not conn:
        return
    menu = """
===== SCHOOL PEER HELP DESK =====
1. Register
2. Login
3. Post a Problem
4. Search Problems
5. Volunteer to Help
6. View Volunteers for My Problem
7. Mark Problem Solved & Rate Helper
8. Track My Problems
9. View Top Helpers
0. Exit
"""
    actions = {
        '1': register_student, '2': login_student, '3': create_problem,
        '4': search_problems, '5': volunteer_to_help, '6': view_volunteers,
        '7': mark_solved_and_rate, '8': track_problems, '9': view_helper_ratings,
    }
    while True:
        print(menu)
        if current_user:
            print(f"Logged in as: {current_user['name']}")
        choice = input("Enter choice: ").strip()
        if choice == '0':
            print("Goodbye!")
            conn.close()
            break
        action = actions.get(choice)
        if action:
            action(conn)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main_menu()
