import streamlit as st
import mysql.connector
import pandas as pd
from datetime import date

st.set_page_config(page_title="Library System")

st.markdown("""
<style>
.stApp { background-color: #eafae1; }
h1, h2, h3 { color: black !important; }
label { color: black !important; }
input { background-color: white !important; color: black !important; }
div[role="radiogroup"] * { color: black !important; }
.stButton>button { background-color: #166534; color: white; }
div[data-baseweb="select"] > div { background-color: white !important; color: black !important; }
div[role="option"] { color: black !important; }
[data-testid="stTable"], table { color: black !important; }
.card {
    background: white;
    border-left: 4px solid #166534;
    border-radius: 8px;
    padding: 14px 18px;
    text-align: center;
}
.card-num { font-size: 1.8rem; font-weight: 700; color: #166534; }
.card-label { font-size: 0.78rem; color: #4a7c59; font-weight: 600; text-transform: uppercase; }
</style>
""", unsafe_allow_html=True)


def get_connection():
    return mysql.connector.connect(
        host="localhost", user="root", password="2004", database="library_system"
    )


if "admin" not in st.session_state:
    st.session_state.admin = False

st.title("Library Management System")

menu = st.radio("Select", ["View Books", "Admin Login"], horizontal=True)


#VIEW BOOKS 
if menu == "View Books":

    conn = get_connection()
    cursor = conn.cursor()

    # Stats
    cursor.execute("SELECT COUNT(*) FROM books")
    total_books = cursor.fetchone()[0]

    cursor.execute("SELECT SUM(available_copies) FROM books")
    available = cursor.fetchone()[0] or 0

    cursor.execute("SELECT COUNT(*) FROM members WHERE status='active'")
    total_members = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM book_issues WHERE return_date IS NULL")
    active_issues = cursor.fetchone()[0]

    c1, c2, c3, c4 = st.columns(4)
    for col, num, label in zip(
        [c1, c2, c3, c4],
        [total_books, available, total_members, active_issues],
        ["Total Books", "Available", "Members", "Active Issues"]
    ):
        col.markdown(f'<div class="card"><div class="card-num">{num}</div><div class="card-label">{label}</div></div>', unsafe_allow_html=True)

    st.markdown("---")

    # All Books
    st.subheader("All Books")
    cursor.execute("SELECT * FROM books")
    data = cursor.fetchall()
    if data:
        st.dataframe(pd.DataFrame(data, columns=["ID", "Title", "Author", "Category", "Total", "Available"]))
    else:
        st.write("No books available")

    st.markdown("---")

    # Most Borrowed
    st.subheader("Most Borrowed Books")
    cursor.execute("""
        SELECT b.title, b.author, COUNT(*) as times
        FROM book_issues bi JOIN books b ON bi.book_id = b.book_id
        GROUP BY bi.book_id ORDER BY times DESC LIMIT 5
    """)
    top = cursor.fetchall()
    if top:
        st.dataframe(pd.DataFrame(top, columns=["Title", "Author", "Times Borrowed"]))
    else:
        st.write("No borrowing data yet")

    st.markdown("---")

    # Currently Issued
    st.subheader("Currently Issued Books")
    cursor.execute("""
        SELECT b.title, m.username, bi.issue_date, bi.due_date
        FROM book_issues bi
        JOIN books b ON bi.book_id = b.book_id
        JOIN members m ON bi.member_id = m.member_id
        WHERE bi.return_date IS NULL ORDER BY bi.issue_date DESC
    """)
    issued = cursor.fetchall()
    if issued:
        df = pd.DataFrame(issued, columns=["Title", "Member", "Issue Date", "Due Date"])
        df["Status"] = df["Due Date"].apply(lambda d: "Overdue" if d < date.today() else "Active")
        st.dataframe(df)
    else:
        st.write("No books currently issued")

    conn.close()


#ADMIN LOGIN 
if menu == "Admin Login" and not st.session_state.admin:
    st.subheader("Admin Login")
    username = st.text_input("Username", key="login_user")
    password = st.text_input("Password", type="password", key="login_pass")
    if st.button("Login"):
        if username == "admin" and password == "1234":
            st.session_state.admin = True
            st.success("Login successful")
        else:
            st.error("Invalid credentials")


#ADMIN DASHBOARD 
if st.session_state.admin:
    st.subheader("Admin Dashboard")
    st.write("Welcome Admin")
    if st.button("Logout"):
        st.session_state.admin = False

    # Add Book
    st.markdown("---")
    st.subheader("Add Book")
    title = st.text_input("Title", key="book_title")
    author = st.text_input("Author", key="book_author")
    category = st.text_input("Category", key="book_cat")
    total = st.number_input("Total Copies", min_value=1, key="book_total")
    if st.button("Add Book"):
        if not title or not author or not category:
            st.error("Fill all fields")
        else:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO books (title, author, category, total_copies, available_copies) VALUES (%s,%s,%s,%s,%s)",
                (title, author, category, total, total)
            )
            conn.commit()
            conn.close()
            st.success("Book added")

    # Add Member
    st.markdown("---")
    st.subheader("Add Member")
    mem_user = st.text_input("Username", key="mem_user")
    mem_status = st.selectbox("Status", ["active", "inactive"], key="mem_status")
    if st.button("Add Member"):
        if not mem_user:
            st.error("Enter a username")
        else:
            try:
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO members (username, status) VALUES (%s, %s)",
                    (mem_user, mem_status)
                )
                conn.commit()
                conn.close()
                st.success("Member added")
            except mysql.connector.IntegrityError:
                st.error("Username already exists")

    # Issue Book
    st.markdown("---")
    st.subheader("Issue Book")
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT book_id, title FROM books WHERE available_copies > 0")
    books = cursor.fetchall()
    cursor.execute("SELECT member_id, username FROM members WHERE status='active'")
    members = cursor.fetchall()
    conn.close()

    book_dict = {f"{b[1]} (ID:{b[0]})": b[0] for b in books}
    member_dict = {f"{m[1]} (ID:{m[0]})": m[0] for m in members}

    selected_book = st.selectbox("Select Book", list(book_dict.keys()))
    selected_member = st.selectbox("Select Member", list(member_dict.keys()))

    if st.button("Issue Book"):
        book_id = book_dict[selected_book]
        member_id = member_dict[selected_member]
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT available_copies FROM books WHERE book_id=%s", (book_id,))
        if cursor.fetchone()[0] > 0:
            cursor.execute(
                "INSERT INTO book_issues (book_id, member_id, issue_date, due_date) VALUES (%s,%s,CURDATE(),CURDATE() + INTERVAL 7 DAY)",
                (book_id, member_id)
            )
            cursor.execute("UPDATE books SET available_copies = available_copies - 1 WHERE book_id=%s", (book_id,))
            conn.commit()
            st.success("Book issued")
        else:
            st.error("Not available")
        conn.close()

    # Return Book
    st.markdown("---")
    st.subheader("Return Book")
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT bi.issue_id, b.title, m.username
        FROM book_issues bi
        JOIN books b ON bi.book_id = b.book_id
        JOIN members m ON bi.member_id = m.member_id
        WHERE bi.return_date IS NULL
    """)
    issued = cursor.fetchall()
    conn.close()

    if issued:
        issue_dict = {f"{i[1]} → {i[2]} (ID:{i[0]})": i[0] for i in issued}
        selected_issue = st.selectbox("Select Issue", list(issue_dict.keys()))
        if st.button("Return Book"):
            issue_id = issue_dict[selected_issue]
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT book_id FROM book_issues WHERE issue_id=%s", (issue_id,))
            book_id = cursor.fetchone()[0]
            cursor.execute("UPDATE book_issues SET return_date = CURDATE() WHERE issue_id=%s", (issue_id,))
            cursor.execute("UPDATE books SET available_copies = available_copies + 1 WHERE book_id=%s", (book_id,))
            conn.commit()
            conn.close()
            st.success("Book returned")
    else:
        st.write("No books to return")