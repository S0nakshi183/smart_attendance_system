from mysql.connector import Error
from config import Config
from database import get_connection

TABLES = [
 """CREATE TABLE IF NOT EXISTS users (
   id INT AUTO_INCREMENT PRIMARY KEY,
   username VARCHAR(50) NOT NULL UNIQUE,
   password_hash VARCHAR(255) NOT NULL,
   role ENUM('admin','teacher','student') NOT NULL,
   created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP) ENGINE=InnoDB""",
 """CREATE TABLE IF NOT EXISTS classes (
   id INT AUTO_INCREMENT PRIMARY KEY,
   name VARCHAR(50) NOT NULL UNIQUE) ENGINE=InnoDB""",
 """CREATE TABLE IF NOT EXISTS teachers (
   id INT AUTO_INCREMENT PRIMARY KEY,
   user_id INT NOT NULL UNIQUE,
   name VARCHAR(100) NOT NULL,
   email VARCHAR(100),
   FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE) ENGINE=InnoDB""",
 """CREATE TABLE IF NOT EXISTS students (
   id INT AUTO_INCREMENT PRIMARY KEY,
   user_id INT NOT NULL UNIQUE,
   roll_no VARCHAR(30) NOT NULL UNIQUE,
   name VARCHAR(100) NOT NULL,
   class_id INT NOT NULL,
   FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
   FOREIGN KEY (class_id) REFERENCES classes(id)) ENGINE=InnoDB""",
 """CREATE TABLE IF NOT EXISTS subjects (
   id INT AUTO_INCREMENT PRIMARY KEY,
   name VARCHAR(100) NOT NULL,
   class_id INT NOT NULL,
   teacher_id INT NULL,
   UNIQUE KEY uq_subject_class (name, class_id),
   FOREIGN KEY (class_id) REFERENCES classes(id),
   FOREIGN KEY (teacher_id) REFERENCES teachers(id) ON DELETE SET NULL) ENGINE=InnoDB""",
 """CREATE TABLE IF NOT EXISTS attendance (
   id INT AUTO_INCREMENT PRIMARY KEY,
   student_id INT NOT NULL,
   subject_id INT NOT NULL,
   class_id INT NOT NULL,
   att_date DATE NOT NULL,
   status ENUM('PRESENT','ABSENT') NOT NULL,
   marked_by INT NULL,
   method ENUM('MANUAL','FACE') NOT NULL DEFAULT 'MANUAL',
   UNIQUE KEY uq_attendance (student_id, subject_id, att_date),
   FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
   FOREIGN KEY (subject_id) REFERENCES subjects(id) ON DELETE CASCADE,
   FOREIGN KEY (class_id) REFERENCES classes(id),
   FOREIGN KEY (marked_by) REFERENCES users(id) ON DELETE SET NULL) ENGINE=InnoDB""",
 """CREATE TABLE IF NOT EXISTS face_descriptors (
   id INT AUTO_INCREMENT PRIMARY KEY,
   student_id INT NOT NULL,
   descriptor TEXT NOT NULL,
   created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
   FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE) ENGINE=InnoDB""",
 ]
try:
     conn = get_connection(with_db=False)
     cur = conn.cursor()
     cur.execute(f"CREATE DATABASE IF NOT EXISTS `{Config.DB_NAME}`")
     cur.execute(f"USE `{Config.DB_NAME}`")
     for t in TABLES:
         cur.execute(t)
     cur.execute("SELECT COUNT(*) FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=%s AND TABLE_NAME='attendance' AND COLUMN_NAME='method'", (Config.DB_NAME,))
     if cur.fetchone()[0] == 0:
         cur.execute("ALTER TABLE attendance ADD COLUMN method ENUM('MANUAL','FACE') NOT NULL DEFAULT 'MANUAL'")
     conn.commit()
     conn.close()
     print(f"Done! Database '{Config.DB_NAME}' and all tables are ready.")
except (Error, RuntimeError) as e:
     print("FAILED:", e)



# import os
# import psycopg2
# from config import Config
# from database import get_connection, query

# def init_db():
#     conn = get_connection()
#     cur = conn.cursor()
    
#     # 1. Users Table
#     cur.execute("""
#     CREATE TABLE IF NOT EXISTS users (
#         id SERIAL PRIMARY KEY,
#         full_name VARCHAR(100) NOT NULL,
#         email VARCHAR(120) UNIQUE NOT NULL,
#         password_hash VARCHAR(255) NOT NULL,
#         role VARCHAR(20) NOT NULL CHECK (role IN ('admin','teacher','student')),
#         is_active BOOLEAN DEFAULT TRUE,
#         created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
#     )
#     """)

#     # 2. Classes Table
#     cur.execute("""
#     CREATE TABLE IF NOT EXISTS classes (
#         id SERIAL PRIMARY KEY,
#         name VARCHAR(100) UNIQUE NOT NULL,
#         section VARCHAR(20),
#         created_by INTEGER REFERENCES users(id) ON DELETE SET NULL,
#         created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
#     )
#     """)

#     # 3. Subjects Table
#     cur.execute("""
#     CREATE TABLE IF NOT EXISTS subjects (
#         id SERIAL PRIMARY KEY,
#         name VARCHAR(100) UNIQUE NOT NULL,
#         created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
#     )
#     """)

#     # 4. Teachers Table
#     cur.execute("""
#     CREATE TABLE IF NOT EXISTS teachers (
#         id SERIAL PRIMARY KEY,
#         user_id INTEGER UNIQUE REFERENCES users(id) ON DELETE CASCADE,
#         subject VARCHAR(100),
#         class_id INTEGER REFERENCES classes(id) ON DELETE SET NULL,
#         created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
#     )
#     """)

#     # 5. Students Table
#     cur.execute("""
#     CREATE TABLE IF NOT EXISTS students (
#         id SERIAL PRIMARY KEY,
#         user_id INTEGER UNIQUE REFERENCES users(id) ON DELETE CASCADE,
#         roll_no VARCHAR(50),
#         class_id INTEGER REFERENCES classes(id) ON DELETE SET NULL,
#         face_encoding TEXT,
#         created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
#     )
#     """)

#     # 6. Attendance Table
#     cur.execute("""
#     CREATE TABLE IF NOT EXISTS attendance (
#         id SERIAL PRIMARY KEY,
#         student_id INTEGER REFERENCES students(id) ON DELETE CASCADE,
#         class_id INTEGER REFERENCES classes(id) ON DELETE SET NULL,
#         subject_id INTEGER REFERENCES subjects(id) ON DELETE SET NULL,
#         date DATE NOT NULL,
#         status VARCHAR(20) DEFAULT 'present' CHECK (status IN ('present','absent','late')),
#         marked_by INTEGER REFERENCES users(id) ON DELETE SET NULL,
#         created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
#         UNIQUE(student_id, class_id, subject_id, date)
#     )
#     """)

#     conn.commit()
#     cur.close()
#     conn.close()
#     print("Database tables created successfully!")

# if __name__ == "__main__":
#     init_db()