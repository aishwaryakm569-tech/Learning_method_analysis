
from flask import (
    Flask, render_template, request, redirect, url_for,
    session, flash
)
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta, timezone
import pandas as pd
import os
import sqlite3
import json
from io import BytesIO

from question_bank import QUESTION_BANK
from learning_content import LEARNING_CONTENT

app = Flask(__name__)
app.secret_key = os.environ.get(
    "SECRET_KEY",
    "change-this-development-secret-key-before-deployment"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "student_data_v2.csv")
DATABASE = os.path.join(BASE_DIR, "users.db")

REQUIRED_COLUMNS = [
    "Student ID", "Concept", "Learning Method", "Study Time",
    "Confidence", "Immediate Score", "Delayed Score"
]

ALL_COLUMNS = REQUIRED_COLUMNS + [
    "Retention", "Score Difference", "Attempt ID"
]

ALLOWED_CONCEPTS = [
    "DBMS", "Python", "C Language", "C++", "Java", "AIML"
]

ALLOWED_METHODS = [
    "Practice/Quiz",
    "Video Learning",
    "Notes",
    "AI-Assisted Learning",
    "Flashcard Learning",
    "Mind Mapping",
    "Audio Learning",
    "Gamified Learning"
]


# =====================================================
# DATABASE
# =====================================================

def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():

    with get_db_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL UNIQUE,
                username TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL
            )
        """)

        columns = [
            row["name"]
            for row in connection.execute(
                "PRAGMA table_info(users)"
            ).fetchall()
        ]

        if "role" not in columns:
            connection.execute("""
                ALTER TABLE users
                ADD COLUMN role TEXT NOT NULL DEFAULT 'student'
            """)

        admin = connection.execute(
            "SELECT id FROM users WHERE username = ?",
            ("admin",)
        ).fetchone()

        if admin is None:
            connection.execute("""
                INSERT INTO users
                (student_id, username, password_hash, role)
                VALUES (?, ?, ?, ?)
            """, (
                "ADMIN",
                "admin",
                generate_password_hash("Admin@123"),
                "admin"
            ))

        connection.execute("""
            CREATE TABLE IF NOT EXISTS quiz_attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL,
                concept TEXT NOT NULL,
                learning_method TEXT NOT NULL,
                study_time REAL NOT NULL,
                confidence INTEGER NOT NULL,
                immediate_score REAL,
                immediate_answers TEXT,
                created_at TEXT NOT NULL,
                delayed_due_at TEXT,
                delayed_score REAL,
                delayed_answers TEXT,
                completed_at TEXT,
                status TEXT NOT NULL DEFAULT 'immediate_pending'
            )
        """)

        attempt_columns = [
            row["name"]
            for row in connection.execute(
                "PRAGMA table_info(quiz_attempts)"
            ).fetchall()
        ]

        if "display_student_id" not in attempt_columns:
            connection.execute("""
                ALTER TABLE quiz_attempts
                ADD COLUMN display_student_id TEXT
            """)

        if "learning_completed" not in attempt_columns:
            connection.execute("""
                ALTER TABLE quiz_attempts
                ADD COLUMN learning_completed INTEGER NOT NULL DEFAULT 0
            """)

        # Keep the 4-day delayed-test schedule.
        # Existing completed attempts are not changed.
        pending_attempts = connection.execute("""
            SELECT id, created_at
            FROM quiz_attempts
            WHERE status = 'delayed_pending'
              AND immediate_score IS NOT NULL
              AND created_at IS NOT NULL
        """).fetchall()

        for pending_attempt in pending_attempts:
            try:
                created_value = datetime.fromisoformat(
                    pending_attempt["created_at"]
                )

                if created_value.tzinfo is None:
                    created_value = created_value.replace(
                        tzinfo=timezone.utc
                    )

                new_due_at = created_value + timedelta(days=4)

                connection.execute("""
                    UPDATE quiz_attempts
                    SET delayed_due_at = ?
                    WHERE id = ?
                """, (
                    new_due_at.isoformat(),
                    pending_attempt["id"]
                ))

            except (ValueError, TypeError):
                pass

        connection.commit()


initialize_database()


# =====================================================
# DATE AND TIME HELPERS
# =====================================================

def current_utc():
    return datetime.now(timezone.utc)


def parse_datetime(value):

    if not value:
        return None

    try:
        result = datetime.fromisoformat(value)

        if result.tzinfo is None:
            result = result.replace(tzinfo=timezone.utc)

        return result

    except (ValueError, TypeError):
        return None


def format_local_datetime(value):

    date_value = parse_datetime(value)

    if date_value is None:
        return "Not available"

    return date_value.astimezone().strftime(
        "%d-%m-%Y %I:%M %p"
    )


# =====================================================
# LOGIN DECORATORS
# =====================================================

def login_required(route_function):

    @wraps(route_function)
    def wrapper(*args, **kwargs):

        if "student_id" not in session:
            flash("Please log in to continue.", "error")
            return redirect(url_for("login"))

        return route_function(*args, **kwargs)

    return wrapper


def admin_required(route_function):

    @wraps(route_function)
    def wrapper(*args, **kwargs):

        if "admin_id" not in session:
            flash("Please log in as admin to continue.", "error")
            return redirect(url_for("admin_login"))

        return route_function(*args, **kwargs)

    return wrapper


def record_access_required(route_function):

    @wraps(route_function)
    def wrapper(*args, **kwargs):

        if "student_id" not in session and "admin_id" not in session:
            flash("Please log in to continue.", "error")
            return redirect(url_for("login"))

        return route_function(*args, **kwargs)

    return wrapper


# =====================================================
# DATA FUNCTIONS
# =====================================================

def read_student_data():

    if not os.path.exists(FILE_NAME) or os.path.getsize(FILE_NAME) == 0:
        return pd.DataFrame(columns=ALL_COLUMNS)

    try:
        data = pd.read_csv(FILE_NAME)
    except pd.errors.EmptyDataError:
        return pd.DataFrame(columns=ALL_COLUMNS)

    for column in ALL_COLUMNS:
        if column not in data.columns:
            data[column] = ""

    numeric_columns = [
        "Study Time", "Confidence", "Immediate Score",
        "Delayed Score", "Retention", "Score Difference"
    ]

    for column in numeric_columns:
        data[column] = pd.to_numeric(
            data[column], errors="coerce"
        )

    data["Study Time"] = data["Study Time"].fillna(0)
    data["Confidence"] = data["Confidence"].fillna(0)
    data["Immediate Score"] = data["Immediate Score"].fillna(0)

    return data[ALL_COLUMNS]


def calculate_derived_columns(data):

    data = data.copy()

    data["Retention"] = data.apply(
        lambda row: round(
            float(row["Delayed Score"]) /
            float(row["Immediate Score"]) * 100, 2
        ) if pd.notna(row["Delayed Score"])
        and float(row["Immediate Score"]) > 0 else "",
        axis=1
    )

    data["Score Difference"] = data.apply(
        lambda row: round(
            abs(float(row["Delayed Score"]) -
                float(row["Immediate Score"])), 2
        ) if pd.notna(row["Delayed Score"]) else "",
        axis=1
    )

    return data


def get_display_student_id(attempt):

    try:
        entered_id = attempt["display_student_id"]
    except (KeyError, IndexError):
        entered_id = None

    return (
        str(entered_id).strip()
        if entered_id and str(entered_id).strip()
        else attempt["student_id"]
    )


def remove_duplicate_attempt_rows(data):
    """Remove repeated rows carrying the same non-empty Attempt ID."""

    data = data.copy()
    ids = data["Attempt ID"].fillna("").astype(str).str.strip()
    data["_row_order"] = range(len(data))

    manual_rows = data[ids == ""]

    quiz_rows = data[ids != ""].drop_duplicates(
        subset=["Attempt ID"], keep="last"
    )

    result = pd.concat([manual_rows, quiz_rows], ignore_index=True)
    result = result.sort_values("_row_order", kind="stable")

    return result.drop(columns=["_row_order"]).reset_index(drop=True)


def _attempt_record(attempt):

    immediate = float(attempt["immediate_score"] or 0)

    delayed = (
        float(attempt["delayed_score"])
        if attempt["delayed_score"] is not None else None
    )

    retention = (
        round(delayed / immediate * 100, 2)
        if delayed is not None and immediate > 0 else ""
    )

    difference = (
        round(abs(delayed - immediate), 2)
        if delayed is not None else ""
    )

    return {
        "Student ID": get_display_student_id(attempt),
        "Concept": attempt["concept"],
        "Learning Method": attempt["learning_method"],
        "Study Time": attempt["study_time"],
        "Confidence": attempt["confidence"],
        "Immediate Score": immediate,
        "Delayed Score": delayed if delayed is not None else "",
        "Retention": retention,
        "Score Difference": difference,
        "Attempt ID": str(attempt["id"])
    }


def save_immediate_attempt(attempt):

    if attempt is not None and attempt["immediate_score"] is not None:
        sync_quiz_attempts_to_csv()


def update_completed_attempt(attempt):

    if attempt is not None:
        sync_quiz_attempts_to_csv()


def sync_quiz_attempts_to_csv():
    """Rebuild quiz rows from SQLite while retaining manual CSV rows."""

    with get_db_connection() as connection:

        attempts = connection.execute("""
            SELECT * FROM quiz_attempts
            WHERE immediate_score IS NOT NULL
            ORDER BY id
        """).fetchall()

    data = read_student_data()

    attempts_df = pd.DataFrame(
        [_attempt_record(a) for a in attempts],
        columns=ALL_COLUMNS
    )

    db_keys = set()

    for attempt in attempts:

        db_keys.add((
            str(get_display_student_id(attempt)).strip().casefold(),
            str(attempt["concept"]).strip().casefold(),
            str(attempt["learning_method"]).strip().casefold()
        ))

    csv_ids = data["Attempt ID"].fillna("").astype(str).str.strip()
    is_old_attempt_id = csv_ids.ne("")

    row_keys = data.apply(lambda row: (
        str(row["Student ID"]).strip().casefold(),
        str(row["Concept"]).strip().casefold(),
        str(row["Learning Method"]).strip().casefold()
    ), axis=1)

    is_legacy_quiz_row = row_keys.isin(db_keys)

    preserved = data[
        ~(is_old_attempt_id | is_legacy_quiz_row)
    ].copy()

    combined = pd.concat(
        [preserved, attempts_df],
        ignore_index=True
    )

    combined = combined[ALL_COLUMNS]
    combined.to_csv(FILE_NAME, index=False)

    return combined


def get_owned_attempt(attempt_id):

    with get_db_connection() as connection:

        attempt = connection.execute("""
            SELECT * FROM quiz_attempts
            WHERE id = ? AND student_id = ?
        """, (
            attempt_id,
            session["student_id"]
        )).fetchone()

    return attempt


# =====================================================
# METHOD-BASED QUIZ QUESTION SELECTION
# =====================================================

def get_quiz_questions(concept, quiz_type, learning_method):
    """
    Select questions according to the chosen learning method.

    Each concept has:
        10 immediate questions
        10 delayed questions

    The 20 questions are combined and rotated according to the
    selected learning method. The first 10 become the immediate
    questions and the remaining 10 become the delayed questions.
    """

    concept_bank = QUESTION_BANK.get(concept)

    if not concept_bank:
        return None

    if learning_method not in ALLOWED_METHODS:
        return None

    immediate_questions = concept_bank.get("immediate", [])
    delayed_questions = concept_bank.get("delayed", [])

    if (
        len(immediate_questions) != 10
        or len(delayed_questions) != 10
    ):
        return None

    all_questions = immediate_questions + delayed_questions

    method_index = ALLOWED_METHODS.index(learning_method)

    start_index = (method_index * 2) % len(all_questions)

    rotated_questions = (
        all_questions[start_index:] +
        all_questions[:start_index]
    )

    if quiz_type == "immediate":
        return rotated_questions[:10]

    elif quiz_type == "delayed":
        return rotated_questions[10:20]

    return None


def prepare_questions_for_template(questions):

    return [
        {
            "question": question[0],
            "options": question[1]
        }
        for question in questions
    ]


def calculate_quiz_score(questions, submitted_answers):

    score = 0
    saved_answers = []

    for index, question in enumerate(questions):

        answer = submitted_answers.get(f"q{index}")

        if answer is None or not answer.isdigit():
            return None, None

        answer_index = int(answer)

        if answer_index < 0 or answer_index >= len(question[1]):
            return None, None

        correct_index = int(question[2])

        if answer_index == correct_index:
            score += 10

        saved_answers.append(answer_index)

    return score, saved_answers


# =====================================================
# STUDENT REGISTRATION
# =====================================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if "student_id" in session:
        return redirect(url_for("home"))

    if request.method == "POST":

        student_id = request.form.get("student_id", "").strip()
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not student_id or not username or not password:
            flash("Please fill in all the fields.", "error")
            return render_template("register.html")

        if len(password) < 6:
            flash("Password must contain at least 6 characters.", "error")
            return render_template("register.html")

        try:

            with get_db_connection() as connection:

                connection.execute("""
                    INSERT INTO users
                    (student_id, username, password_hash, role)
                    VALUES (?, ?, ?, 'student')
                """, (
                    student_id,
                    username,
                    generate_password_hash(password)
                ))

                connection.commit()

            flash("Registration successful. Please log in.", "success")
            return redirect(url_for("login"))

        except sqlite3.IntegrityError:

            flash(
                "Student ID or username is already registered.",
                "error"
            )

    return render_template("register.html")


# =====================================================
# STUDENT LOGIN
# =====================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if "student_id" in session:
        return redirect(url_for("home"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        with get_db_connection() as connection:

            user = connection.execute("""
                SELECT * FROM users
                WHERE username = ? AND role = 'student'
            """, (username,)).fetchone()

        if user and check_password_hash(
            user["password_hash"], password
        ):

            session.clear()
            session["student_id"] = user["student_id"]
            session["username"] = user["username"]

            return redirect(url_for("home"))

        flash("Invalid username or password.", "error")

    return render_template("login.html")


# =====================================================
# ADMIN REGISTRATION
# =====================================================

@app.route("/admin_register", methods=["GET", "POST"])
def admin_register():

    if "admin_id" in session:
        return redirect(url_for("admin_dashboard"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not username or not password or not confirm_password:
            flash("Please fill in all the fields.", "error")
            return render_template("admin_register.html")

        if len(password) < 8:
            flash(
                "Password must contain at least 8 characters.",
                "error"
            )
            return render_template("admin_register.html")

        if password != confirm_password:
            flash("Passwords do not match.", "error")
            return render_template("admin_register.html")

        admin_student_id = "ADMIN_" + username

        try:

            with get_db_connection() as connection:

                existing_user = connection.execute("""
                    SELECT id FROM users
                    WHERE username = ? OR student_id = ?
                """, (
                    username,
                    admin_student_id
                )).fetchone()

                if existing_user:

                    flash(
                        "Username is already registered. Choose another.",
                        "error"
                    )

                    return render_template("admin_register.html")

                connection.execute("""
                    INSERT INTO users
                    (student_id, username, password_hash, role)
                    VALUES (?, ?, ?, 'admin')
                """, (
                    admin_student_id,
                    username,
                    generate_password_hash(password)
                ))

                connection.commit()

            flash(
                "Admin registration successful. Please log in.",
                "success"
            )

            return redirect(url_for("admin_login"))

        except sqlite3.IntegrityError:

            flash(
                "Username already exists. Please choose another.",
                "error"
            )

    return render_template("admin_register.html")


# =====================================================
# ADMIN LOGIN
# =====================================================

@app.route("/admin_login", methods=["GET", "POST"])
def admin_login():

    if "admin_id" in session:
        return redirect(url_for("admin_dashboard"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        with get_db_connection() as connection:

            admin = connection.execute("""
                SELECT * FROM users
                WHERE username = ? AND role = 'admin'
            """, (username,)).fetchone()

        if admin and check_password_hash(
            admin["password_hash"], password
        ):

            session.clear()
            session["admin_id"] = admin["id"]
            session["admin_username"] = admin["username"]

            return redirect(url_for("admin_dashboard"))

        flash("Invalid admin username or password.", "error")

    return render_template("admin_login.html")


# =====================================================
# ADMIN DASHBOARD
# =====================================================

@app.route("/admin_dashboard")
@admin_required
def admin_dashboard():

    data = sync_quiz_attempts_to_csv()

    numeric_columns = [
        "Study Time", "Confidence", "Immediate Score", "Delayed Score",
        "Retention", "Score Difference"
    ]

    for column in numeric_columns:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    if not data.empty:

        total_students = (
            data["Student ID"]
            .astype(str)
            .str.strip()
            .replace("", pd.NA)
            .dropna()
            .nunique()
        )

        completed_data = data[data["Delayed Score"].notna()]

        average_score = round(
            data["Immediate Score"].mean(), 2
        )

        average_retention = (
            round(completed_data["Retention"].mean(), 2)
            if not completed_data.empty else 0
        )

        method_data = (
            data.groupby("Learning Method")
            .agg(
                Average_Immediate_Score=("Immediate Score", "mean"),
                Average_Delayed_Score=("Delayed Score", "mean"),
                Average_Retention=("Retention", "mean"),
                Total_Records=("Learning Method", "count")
            )
            .round(2)
            .reset_index()
            .to_dict(orient="records")
        )

        records = data.reset_index().to_dict(orient="records")

    else:

        total_students = 0
        average_score = 0
        average_retention = 0
        method_data = []
        records = []

    return render_template(
        "admin_dashboard.html",
        total_students=total_students,
        total_records=len(data),
        average_score=average_score,
        average_retention=average_retention,
        method_data=method_data,
        records=records
    )


# =====================================================
# ADMIN LOGOUT
# =====================================================

@app.route("/admin_logout")
@admin_required
def admin_logout():

    session.clear()
    flash("Admin logged out successfully.", "success")

    return redirect(url_for("admin_login"))


# =====================================================
# FORGOT PASSWORD
# =====================================================

@app.route("/forgot_password", methods=["GET", "POST"])
def forgot_password():

    if request.method == "POST":

        student_id = request.form.get("student_id", "").strip()
        username = request.form.get("username", "").strip()
        new_password = request.form.get("new_password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not all([
            student_id, username,
            new_password, confirm_password
        ]):

            flash("Please fill in all the fields.", "error")
            return render_template("forgot_password.html")

        if len(new_password) < 6:

            flash(
                "Password must contain at least 6 characters.",
                "error"
            )

            return render_template("forgot_password.html")

        if new_password != confirm_password:

            flash(
                "The passwords do not match. Please try again.",
                "error"
            )

            return render_template("forgot_password.html")

        with get_db_connection() as connection:

            user = connection.execute("""
                SELECT id FROM users
                WHERE student_id = ?
                AND username = ?
                AND role = 'student'
            """, (student_id, username)).fetchone()

            if user is None:

                flash(
                    "Student ID and username do not match our records.",
                    "error"
                )

                return render_template("forgot_password.html")

            connection.execute("""
                UPDATE users
                SET password_hash = ?
                WHERE id = ?
            """, (
                generate_password_hash(new_password),
                user["id"]
            ))

            connection.commit()

        flash(
            "Password reset successful. Please log in with your new password.",
            "success"
        )

        return redirect(url_for("login"))

    return render_template("forgot_password.html")


# =====================================================
# STUDENT LOGOUT
# =====================================================

@app.route("/logout")
@login_required
def logout():

    session.clear()
    flash("You have been logged out.", "success")

    return redirect(url_for("login"))


# =====================================================
# HOME
# =====================================================

@app.route("/")
def index():

    if "student_id" in session:
        return redirect(url_for("home"))

    if "admin_id" in session:
        return redirect(url_for("admin_dashboard"))

    return redirect(url_for("login"))


@app.route("/home")
@login_required
def home():

    return render_template(
        "form.html",
        student_id=session["student_id"]
    )


# =====================================================
# START LEARNING SESSION
# =====================================================

@app.route("/analyze", methods=["POST"])
@login_required
def analyze():

    try:

        entered_student_id = request.form.get(
            "student_id", ""
        ).strip()

        concept = request.form.get("concept", "").strip()
        learning_method = request.form.get(
            "learning_method", ""
        ).strip()

        if not entered_student_id:
            raise ValueError

        if concept not in ALLOWED_CONCEPTS:
            raise ValueError

        if learning_method not in ALLOWED_METHODS:
            raise ValueError

        if get_quiz_questions(
            concept, "immediate", learning_method
        ) is None:

            flash(
                "Questions are not available for this concept and method.",
                "error"
            )

            return redirect(url_for("home"))

    except (KeyError, ValueError, TypeError):

        flash("Please enter valid learning details.", "error")
        return redirect(url_for("home"))

    created_at = current_utc().isoformat()

    with get_db_connection() as connection:

        cursor = connection.execute("""
            INSERT INTO quiz_attempts (
                student_id,
                display_student_id,
                concept,
                learning_method,
                study_time,
                confidence,
                created_at,
                status
            )
            VALUES (?, ?, ?, ?, 0, 0, ?, 'immediate_pending')
        """, (
            session["student_id"],
            entered_student_id,
            concept,
            learning_method,
            created_at
        ))

        attempt_id = cursor.lastrowid
        connection.commit()

    return redirect(
        url_for("learning_page", attempt_id=attempt_id)
    )


# =====================================================
# LEARNING ACTIVITY AND STUDY DETAILS
# =====================================================

@app.route("/learning/<int:attempt_id>", methods=["GET", "POST"])
@login_required
def learning_page(attempt_id):

    attempt = get_owned_attempt(attempt_id)

    if attempt is None:

        flash("Learning session not found.", "error")
        return redirect(url_for("home"))

    if attempt["status"] != "immediate_pending":

        flash("This learning session is no longer available.", "error")
        return redirect(url_for("quiz_status", attempt_id=attempt_id))

    concept = attempt["concept"]
    method = attempt["learning_method"]

    material = LEARNING_CONTENT.get(concept)

    if material is None:

        flash("Learning material is not available.", "error")
        return redirect(url_for("home"))

    video_search = (
        "https://www.youtube.com/results?search_query="
        + concept.replace(" ", "+")
        + "+tutorial"
    )

    if request.method == "POST":

        try:

            study_time = float(
                request.form.get("study_time", "")
            )

            confidence = int(
                request.form.get("confidence", "")
            )

            if study_time <= 0:
                raise ValueError

            if confidence < 1 or confidence > 5:
                raise ValueError

        except (ValueError, TypeError):

            flash(
                "Please enter valid study time and confidence level.",
                "error"
            )

            return render_template(
                "learning.html",
                attempt=attempt,
                material=material,
                method=method,
                concept=concept,
                video_search=video_search
            )

        with get_db_connection() as connection:

            connection.execute("""
                UPDATE quiz_attempts
                SET study_time = ?,
                    confidence = ?,
                    learning_completed = 1
                WHERE id = ?
                AND student_id = ?
                AND status = 'immediate_pending'
            """, (
                study_time,
                confidence,
                attempt_id,
                session["student_id"]
            ))

            connection.commit()

        return redirect(
            url_for("immediate_quiz", attempt_id=attempt_id)
        )

    return render_template(
        "learning.html",
        attempt=attempt,
        material=material,
        method=method,
        concept=concept,
        video_search=video_search
    )


# =====================================================
# IMMEDIATE QUIZ
# =====================================================

@app.route("/quiz/<int:attempt_id>/immediate", methods=["GET", "POST"])
@login_required
def immediate_quiz(attempt_id):

    attempt = get_owned_attempt(attempt_id)

    if attempt is None:

        flash("Quiz attempt not found.", "error")
        return redirect(url_for("home"))

    if attempt["status"] != "immediate_pending":

        flash("The immediate quiz has already been submitted.", "error")
        return redirect(url_for("delayed_tests"))

    # Students must complete the learning activity and
    # submit study time and confidence before starting.
    if not attempt["learning_completed"]:

        flash(
            "Please complete the learning activity and enter your study details first.",
            "error"
        )

        return redirect(
            url_for("learning_page", attempt_id=attempt_id)
        )

    questions = get_quiz_questions(
        attempt["concept"],
        "immediate",
        attempt["learning_method"]
    )

    if questions is None:

        flash("Questions are not available for this concept.", "error")
        return redirect(url_for("home"))

    if request.method == "POST":

        score, answers = calculate_quiz_score(
            questions, request.form
        )

        if score is None:

            flash("Please answer all 10 questions.", "error")

            return render_template(
                "quiz.html",
                questions=prepare_questions_for_template(questions),
                attempt_id=attempt_id,
                concept=attempt["concept"],
                quiz_type="Immediate"
            )

        now = current_utc()
        due_at = now + timedelta(days=4)

        with get_db_connection() as connection:

            connection.execute("""
                UPDATE quiz_attempts
                SET immediate_score = ?,
                    immediate_answers = ?,
                    delayed_due_at = ?,
                    status = 'delayed_pending'
                WHERE id = ?
                AND student_id = ?
                AND status = 'immediate_pending'
            """, (
                score,
                json.dumps(answers),
                due_at.isoformat(),
                attempt_id,
                session["student_id"]
            ))

            connection.commit()

            updated_attempt = connection.execute("""
                SELECT * FROM quiz_attempts
                WHERE id = ? AND student_id = ?
            """, (
                attempt_id,
                session["student_id"]
            )).fetchone()

        save_immediate_attempt(updated_attempt)

        return redirect(
            url_for("quiz_status", attempt_id=attempt_id)
        )

    return render_template(
        "quiz.html",
        questions=prepare_questions_for_template(questions),
        attempt_id=attempt_id,
        concept=attempt["concept"],
        quiz_type="Immediate"
    )


# =====================================================
# QUIZ STATUS
# =====================================================

@app.route("/quiz/<int:attempt_id>/status")
@login_required
def quiz_status(attempt_id):

    attempt = get_owned_attempt(attempt_id)

    if attempt is None:

        flash("Quiz attempt not found.", "error")
        return redirect(url_for("home"))

    due_display = format_local_datetime(
        attempt["delayed_due_at"]
    )

    return render_template(
        "quiz_status.html",
        attempt=attempt,
        due_display=due_display
    )


# =====================================================
# ALL DELAYED TESTS
# =====================================================


# =====================================================
# ALL DELAYED TESTS
# =====================================================

@app.route("/delayed_tests")
@login_required
def delayed_tests():

    with get_db_connection() as connection:

        attempts = connection.execute("""
            SELECT * FROM quiz_attempts
            WHERE student_id = ?
            AND status IN ('delayed_pending', 'completed')
            ORDER BY id DESC
        """, (session["student_id"],)).fetchall()

    attempt_list = []

    now = current_utc()

    for item in attempts:

        due_at = parse_datetime(item["delayed_due_at"])

        ready = (
            item["status"] == "delayed_pending"
            and due_at is not None
            and now >= due_at
        )

        attempt_list.append({
            "id": item["id"],
            "student_id": item["student_id"],
            "display_student_id": get_display_student_id(item),
            "concept": item["concept"],
            "learning_method": item["learning_method"],
            "immediate_score": item["immediate_score"],
            "delayed_score": item["delayed_score"],
            "status": item["status"],
            "ready": ready,
            "due_display": format_local_datetime(
                item["delayed_due_at"]
            )
        })

    return render_template(
        "quiz_status.html",
        attempts=attempt_list
    )


# =====================================================
# DELAYED QUIZ
# =====================================================

@app.route("/quiz/<int:attempt_id>/delayed", methods=["GET", "POST"])
@login_required
def delayed_quiz(attempt_id):

    attempt = get_owned_attempt(attempt_id)

    if attempt is None:

        flash("Quiz attempt not found.", "error")
        return redirect(url_for("home"))

    if attempt["status"] == "completed":

        return redirect(
            url_for("quiz_result", attempt_id=attempt_id)
        )

    if attempt["status"] != "delayed_pending":

        flash("Complete the immediate quiz first.", "error")
        return redirect(url_for("home"))

    due_at = parse_datetime(attempt["delayed_due_at"])

    if due_at is None or current_utc() < due_at:

        flash(
            "Your delayed quiz will be available after 4 days.",
            "error"
        )

        return redirect(
            url_for("quiz_status", attempt_id=attempt_id)
        )

    questions = get_quiz_questions(
        attempt["concept"],
        "delayed",
        attempt["learning_method"]
    )

    if questions is None:

        flash("Delayed questions are not available.", "error")
        return redirect(url_for("delayed_tests"))

    if request.method == "POST":

        score, answers = calculate_quiz_score(
            questions, request.form
        )

        if score is None:

            flash("Please answer all 10 questions.", "error")

            return render_template(
                "quiz.html",
                questions=prepare_questions_for_template(questions),
                attempt_id=attempt_id,
                concept=attempt["concept"],
                quiz_type="Delayed"
            )

        completed_at = current_utc().isoformat()

        with get_db_connection() as connection:

            connection.execute("""
                UPDATE quiz_attempts
                SET delayed_score = ?,
                    delayed_answers = ?,
                    completed_at = ?,
                    status = 'completed'
                WHERE id = ?
                AND student_id = ?
                AND status = 'delayed_pending'
            """, (
                score,
                json.dumps(answers),
                completed_at,
                attempt_id,
                session["student_id"]
            ))

            connection.commit()

            completed_attempt = connection.execute("""
                SELECT * FROM quiz_attempts
                WHERE id = ? AND student_id = ?
            """, (
                attempt_id,
                session["student_id"]
            )).fetchone()

        update_completed_attempt(completed_attempt)

        return redirect(
            url_for("quiz_result", attempt_id=attempt_id)
        )

    return render_template(
        "quiz.html",
        questions=prepare_questions_for_template(questions),
        attempt_id=attempt_id,
        concept=attempt["concept"],
        quiz_type="Delayed"
    )


# =====================================================
# FINAL QUIZ RESULT
# =====================================================

@app.route("/quiz/<int:attempt_id>/result")
@login_required
def quiz_result(attempt_id):

    attempt = get_owned_attempt(attempt_id)

    if attempt is None or attempt["status"] != "completed":

        flash("Your delayed quiz is not completed yet.", "error")
        return redirect(url_for("delayed_tests"))

    immediate_score = float(attempt["immediate_score"] or 0)
    delayed_score = float(attempt["delayed_score"] or 0)

    retention = (
        delayed_score / immediate_score * 100
        if immediate_score > 0 else 0
    )

    score_difference = abs(delayed_score - immediate_score)

    return render_template(
        "quiz_result.html",
        attempt=attempt,
        retention=round(retention, 2),
        score_difference=round(score_difference, 2)
    )


# =====================================================
# BULK CSV UPLOAD
# =====================================================

@app.route("/bulk_upload", methods=["GET", "POST"])
@login_required
def bulk_upload():

    if request.method == "GET":
        return render_template("bulk_upload.html")

    uploaded_file = request.files.get("csv_file")

    if uploaded_file is None or uploaded_file.filename == "":

        flash("Please choose a CSV file.", "error")
        return redirect(url_for("bulk_upload"))

    if not uploaded_file.filename.lower().endswith(".csv"):

        flash("Please upload a .csv file.", "error")
        return redirect(url_for("bulk_upload"))

    try:
        incoming = pd.read_csv(BytesIO(uploaded_file.read()))

    except Exception:

        flash(
            "The CSV file could not be read. Please check the file.",
            "error"
        )

        return redirect(url_for("bulk_upload"))

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in incoming.columns
    ]

    if missing_columns:

        flash(
            "CSV is missing these columns: "
            + ", ".join(missing_columns),
            "error"
        )

        return redirect(url_for("bulk_upload"))

    incoming = incoming[REQUIRED_COLUMNS].copy()

    for column in [
        "Student ID", "Concept", "Learning Method"
    ]:

        incoming[column] = (
            incoming[column].astype(str).str.strip()
        )

    if incoming.empty:

        flash("The uploaded CSV has no records.", "error")
        return redirect(url_for("bulk_upload"))

    if incoming[REQUIRED_COLUMNS].isnull().any().any():

        flash(
            "The CSV contains blank required fields.",
            "error"
        )

        return redirect(url_for("bulk_upload"))

    incoming["Concept"] = incoming["Concept"].replace({
        "C language": "C Language",
        "c language": "C Language"
    })

    invalid_concepts = sorted(
        set(incoming["Concept"]) - set(ALLOWED_CONCEPTS)
    )

    invalid_methods = sorted(
        set(incoming["Learning Method"]) - set(ALLOWED_METHODS)
    )

    if invalid_concepts or invalid_methods:

        messages = []

        if invalid_concepts:
            messages.append(
                "Invalid concepts: " + ", ".join(invalid_concepts)
            )

        if invalid_methods:
            messages.append(
                "Invalid learning methods: " + ", ".join(invalid_methods)
            )

        flash(". ".join(messages), "error")
        return redirect(url_for("bulk_upload"))

    numeric_columns = [
        "Study Time", "Confidence",
        "Immediate Score", "Delayed Score"
    ]

    try:

        for column in numeric_columns:

            incoming[column] = pd.to_numeric(
                incoming[column], errors="raise"
            )

    except (ValueError, TypeError):

        flash(
            "Study Time, Confidence and scores must contain numbers.",
            "error"
        )

        return redirect(url_for("bulk_upload"))

    if (incoming["Study Time"] < 0).any():

        flash("Study Time cannot be negative.", "error")
        return redirect(url_for("bulk_upload"))

    if not incoming["Confidence"].between(0, 100).all():

        flash("Confidence must be between 0 and 100.", "error")
        return redirect(url_for("bulk_upload"))

    if not incoming["Immediate Score"].between(0, 100).all():

        flash("Immediate scores must be between 0 and 100.", "error")
        return redirect(url_for("bulk_upload"))

    if not incoming["Delayed Score"].between(0, 100).all():

        flash("Delayed scores must be between 0 and 100.", "error")
        return redirect(url_for("bulk_upload"))

    incoming = calculate_derived_columns(incoming)

    existing = read_student_data()
    before_count = len(existing)

    incoming["Attempt ID"] = ""

    combined = pd.concat(
        [existing, incoming],
        ignore_index=True
    )

    combined = combined.drop_duplicates(
        subset=REQUIRED_COLUMNS,
        keep="first"
    ).reset_index(drop=True)

    added_count = len(combined) - before_count
    skipped_count = len(incoming) - added_count

    combined.to_csv(FILE_NAME, index=False)

    flash(
        f"Upload complete: {added_count} new records added; "
        f"{skipped_count} duplicate records skipped.",
        "success"
    )

    return redirect(url_for("comparison"))


# =====================================================
# COMPARISON PAGE
# =====================================================

@app.route("/comparison")
@record_access_required
def comparison():

    data = sync_quiz_attempts_to_csv()

    for column in [
        "Study Time", "Confidence", "Immediate Score",
        "Delayed Score", "Retention", "Score Difference"
    ]:

        data[column] = pd.to_numeric(
            data[column], errors="coerce"
        )

    valid_delayed = data["Delayed Score"].notna()

    data.loc[valid_delayed, "Score Difference"] = (
        data.loc[valid_delayed, "Delayed Score"] -
        data.loc[valid_delayed, "Immediate Score"]
    ).abs().round(2)

    data.loc[~valid_delayed, "Score Difference"] = float("nan")

    data.to_csv(FILE_NAME, index=False)

    if not data.empty:

        data = data.sort_values(
            by="Student ID",
            key=lambda column: (
                column.astype(str).str.strip().str.lower()
            ),
            kind="stable"
        )

        data = data.reset_index(drop=True)

        records = data.to_dict(orient="records")

        for record in records:

            for column in [
                "Delayed Score",
                "Retention",
                "Score Difference"
            ]:

                value = record[column]

                if pd.isna(value) or value == "":
                    record[column] = "Pending"

            record.pop("Attempt ID", None)

    else:
        records = []

    return render_template(
        "comparison.html",
        records=records
    )


# =====================================================
# EDIT STUDENT RECORD
# =====================================================

@app.route("/edit_record/<int:record_index>", methods=["GET", "POST"])
@record_access_required
def edit_record(record_index):

    if not os.path.exists(FILE_NAME):

        return redirect(
            url_for("admin_dashboard")
            if "admin_id" in session
            else url_for("comparison")
        )

    is_admin = "admin_id" in session
    data = read_student_data().reset_index(drop=True)

    if record_index < 0 or record_index >= len(data):

        return redirect(
            url_for("admin_dashboard")
            if is_admin
            else url_for("comparison")
        )

    if not is_admin:

        if str(data.loc[record_index, "Student ID"]).strip() != session["student_id"]:

            flash("You can edit only your own records.", "error")
            return redirect(url_for("comparison"))

    if request.method == "POST":

        try:

            student_id = (
                str(data.loc[record_index, "Student ID"]).strip()
                if is_admin
                else session["student_id"]
            )

            concept = request.form["concept"].strip()
            learning_method = request.form["learning_method"]

            study_time = float(request.form["study_time"])
            confidence = int(request.form["confidence"])
            immediate_score = float(request.form["immediate_score"])

            delayed_value = request.form.get(
                "delayed_score", ""
            ).strip()

            delayed_score = (
                float(delayed_value) if delayed_value else None
            )

            if concept not in ALLOWED_CONCEPTS:
                raise ValueError("Please select a valid concept.")

            if learning_method not in ALLOWED_METHODS:
                raise ValueError("Please select a valid learning method.")

            if study_time < 0:
                raise ValueError("Study time cannot be negative.")

            if not 0 <= confidence <= 100:
                raise ValueError("Confidence must be between 0 and 100.")

            if not 0 <= immediate_score <= 100:
                raise ValueError("Immediate score must be between 0 and 100.")

            if delayed_score is not None and not 0 <= delayed_score <= 100:
                raise ValueError("Delayed score must be between 0 and 100.")

            retention = (
                delayed_score / immediate_score * 100
                if delayed_score is not None and immediate_score > 0
                else ""
            )

            score_difference = (
                abs(delayed_score - immediate_score)
                if delayed_score is not None
                else ""
            )

            data.loc[record_index] = {
                "Student ID": student_id,
                "Concept": concept,
                "Learning Method": learning_method,
                "Study Time": study_time,
                "Confidence": confidence,
                "Immediate Score": immediate_score,
                "Delayed Score": (
                    delayed_score if delayed_score is not None else ""
                ),
                "Retention": (
                    round(retention, 2) if retention != "" else ""
                ),
                "Score Difference": (
                    round(score_difference, 2)
                    if score_difference != "" else ""
                ),
                "Attempt ID": data.loc[record_index, "Attempt ID"]
            }

            data.to_csv(FILE_NAME, index=False)

            return redirect(
                url_for("admin_dashboard")
                if is_admin
                else url_for("comparison")
            )

        except (ValueError, KeyError) as error:

            record = data.iloc[record_index].to_dict()

            return render_template(
                "edit_record.html",
                record=record,
                record_index=record_index,
                error=str(error)
            )

    record = data.iloc[record_index].to_dict()

    return render_template(
        "edit_record.html",
        record=record,
        record_index=record_index
    )


# =====================================================
# DELETE STUDENT RECORD
# =====================================================

@app.route("/delete_record", methods=["POST"])
@record_access_required
def delete_record():

    is_admin = "admin_id" in session

    if not os.path.exists(FILE_NAME):

        return redirect(
            url_for("admin_dashboard")
            if is_admin
            else url_for("comparison")
        )

    try:

        record_index = int(
            request.form.get("record_index", -1)
        )

        data = read_student_data().reset_index(drop=True)

        if record_index < 0 or record_index >= len(data):

            return redirect(
                url_for("admin_dashboard")
                if is_admin
                else url_for("comparison")
            )

        if not is_admin:

            if str(data.loc[record_index, "Student ID"]).strip() != session["student_id"]:

                flash("You can delete only your own records.", "error")
                return redirect(url_for("comparison"))

        data = data.drop(index=record_index)
        data.to_csv(FILE_NAME, index=False)

    except (ValueError, pd.errors.EmptyDataError):
        pass

    return redirect(
        url_for("admin_dashboard")
        if is_admin
        else url_for("comparison")
    )


# =====================================================
# ANALYSIS PAGE
# =====================================================

@app.route("/analysis")
@login_required
def analysis():

    selected_student_id = request.args.get(
        "student_id", session.get("selected_student_id", "")
    ).strip()

    selected_concept = request.args.get(
        "concept", session.get("selected_concept", "")
    ).strip()

    session["selected_student_id"] = selected_student_id
    session["selected_concept"] = selected_concept

    data = read_student_data()
    data = data[data["Delayed Score"].notna()].copy()

    if selected_student_id:

        data = data[
            data["Student ID"].astype(str).str.strip().str.lower()
            == selected_student_id.lower()
        ]

    if selected_concept:

        data = data[
            data["Concept"].astype(str).str.strip().str.lower()
            == selected_concept.lower()
        ]

    concepts = sorted(
        data["Concept"].dropna().unique().tolist()
    ) if not data.empty else []

    results = []

    if not data.empty:

        method_analysis = (
            data.groupby("Learning Method")
            .agg(
                Average_Immediate_Score=("Immediate Score", "mean"),
                Average_Delayed_Score=("Delayed Score", "mean"),
                Average_Retention=("Retention", "mean")
            )
            .round(2)
            .reset_index()
        )

        results = method_analysis.to_dict(orient="records")

    return render_template(
        "analysis.html",
        concepts=concepts,
        selected_concept=selected_concept,
        selected_student_id=selected_student_id,
        results=results
    )


# =====================================================
# STUDENT DASHBOARD
# =====================================================

@app.route("/dashboard")
@login_required
def dashboard():

    selected_student_id = request.args.get(
        "student_id", session.get("selected_student_id", "")
    ).strip()

    selected_concept = request.args.get(
        "concept", session.get("selected_concept", "")
    ).strip()

    session["selected_student_id"] = selected_student_id
    session["selected_concept"] = selected_concept

    not_found = False

    all_data = read_student_data()
    all_data = all_data[all_data["Delayed Score"].notna()]

    data = all_data.copy()

    if not data.empty:

        if selected_student_id:

            data = data[
                data["Student ID"].astype(str).str.strip().str.lower()
                == selected_student_id.lower()
            ]

        if selected_concept:

            data = data[
                data["Concept"].astype(str).str.strip().str.lower()
                == selected_concept.lower()
            ]

        if data.empty and (selected_student_id or selected_concept):
            not_found = True

    if not all_data.empty:

        student_details = (
            all_data.groupby("Student ID")
            .agg(
                Concepts=("Concept", lambda x: ", ".join(
                    sorted(set(x.dropna().astype(str)))
                )),
                Records=("Concept", "count"),
                Average_Score=("Immediate Score", "mean")
            )
            .round(2)
            .reset_index()
            .to_dict(orient="records")
        )

    else:
        student_details = []

    method_labels = []
    immediate_averages = []
    delayed_averages = []
    retention_averages = []

    student_labels = []
    student_immediate = []
    student_delayed = []

    study_time = []
    study_scores = []
    study_methods = []

    confidence_labels = []
    confidence_scores = []

    total_students = 0
    average_score = 0
    average_retention = 0

    recommendation_method = "Not available"

    recommendation_text = (
        "Add student learning data to receive recommendations."
    )

    performance_level = "Not available"

    if not data.empty:

        method_data = (
            data.groupby("Learning Method")
            .agg(
                immediate=("Immediate Score", "mean"),
                delayed=("Delayed Score", "mean"),
                retention=("Retention", "mean")
            )
            .round(2)
            .reset_index()
        )

        confidence_data = (
            data.groupby("Confidence")["Immediate Score"]
            .mean()
            .round(2)
            .reset_index()
        )

        method_labels = method_data["Learning Method"].tolist()
        immediate_averages = method_data["immediate"].tolist()
        delayed_averages = method_data["delayed"].tolist()
        retention_averages = method_data["retention"].tolist()

        student_labels = data["Concept"].astype(str).tolist()
        student_immediate = data["Immediate Score"].tolist()
        student_delayed = data["Delayed Score"].tolist()

        study_time = data["Study Time"].tolist()
        study_scores = data["Immediate Score"].tolist()
        study_methods = data["Learning Method"].astype(str).tolist()

        confidence_labels = confidence_data["Confidence"].astype(str).tolist()
        confidence_scores = confidence_data["Immediate Score"].tolist()

        total_students = len(data)
        average_score = round(data["Immediate Score"].mean(), 2)
        average_retention = round(data["Retention"].mean(), 2)

        if average_score >= 85:
            performance_level = "Excellent"

        elif average_score >= 70:
            performance_level = "Good"

        elif average_score >= 50:
            performance_level = "Average"

        else:
            performance_level = "Needs Improvement"

        best_method = method_data.sort_values(
            by="retention",
            ascending=False
        ).iloc[0]

        recommendation_method = best_method["Learning Method"]

        recommendation_text = (
            f"{recommendation_method} has the highest average knowledge "
            f"retention in the selected records. Continue using this method "
            f"and practise regularly to improve learning performance."
        )

    return render_template(
        "dashboard.html",
        method_labels=method_labels,
        immediate_averages=immediate_averages,
        delayed_averages=delayed_averages,
        retention_averages=retention_averages,
        student_labels=student_labels,
        student_immediate=student_immediate,
        student_delayed=student_delayed,
        study_time=study_time,
        study_scores=study_scores,
        study_methods=study_methods,
        confidence_labels=confidence_labels,
        confidence_scores=confidence_scores,
        total_students=total_students,
        average_score=average_score,
        average_retention=average_retention,
        selected_student_id=selected_student_id,
        selected_concept=selected_concept,
        not_found=not_found,
        student_details=student_details,
        recommendation_method=recommendation_method,
        recommendation_text=recommendation_text,
        performance_level=performance_level
    )


# =====================================================
# RUN APPLICATION
# =====================================================

if __name__ == "__main__":
    app.run(debug=True)
