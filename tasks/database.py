import sqlite3
import logging
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger('tasks')

DB_PATH = 'db.sqlite3'


@contextmanager
def get_db_connection():
    """Context manager for database connections"""
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        yield conn
    except sqlite3.Error as e:
        logger.error(f"Database connection error: {str(e)}")
        raise
    finally:
        if conn:
            conn.close()


def init_db():
    """Initialize the database with tasks table"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT,
                    due_date TEXT,
                    status TEXT DEFAULT 'pending',
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    updated_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.commit()
            logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Error initializing database: {str(e)}")
        raise


def create_task(title, description, due_date, status='pending'):
    """Create a new task"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO tasks (title, description, due_date, status)
                VALUES (?, ?, ?, ?)
            ''', (title, description, due_date, status))
            conn.commit()
            task_id = cursor.lastrowid
            logger.info(f"Task created successfully with ID: {task_id}")
            return get_task_by_id(task_id)
    except Exception as e:
        logger.error(f"Error creating task: {str(e)}")
        raise


def get_all_tasks():
    """Retrieve all tasks"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM tasks ORDER BY created_at DESC')
            rows = cursor.fetchall()
            tasks = [dict(row) for row in rows]
            logger.info(f"Retrieved {len(tasks)} tasks")
            return tasks
    except Exception as e:
        logger.error(f"Error retrieving tasks: {str(e)}")
        raise


def get_task_by_id(task_id):
    """Retrieve a single task by ID"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
            row = cursor.fetchone()
            if row:
                logger.info(f"Task {task_id} retrieved successfully")
                return dict(row)
            logger.warning(f"Task {task_id} not found")
            return None
    except Exception as e:
        logger.error(f"Error retrieving task {task_id}: {str(e)}")
        raise


def update_task(task_id, title=None, description=None, due_date=None, status=None):
    """Update an existing task"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            # Build dynamic update query
            updates = []
            params = []
            
            if title is not None:
                updates.append('title = ?')
                params.append(title)
            if description is not None:
                updates.append('description = ?')
                params.append(description)
            if due_date is not None:
                updates.append('due_date = ?')
                params.append(due_date)
            if status is not None:
                updates.append('status = ?')
                params.append(status)
            
            if not updates:
                logger.warning(f"No updates provided for task {task_id}")
                return get_task_by_id(task_id)
            
            updates.append('updated_at = ?')
            params.append(datetime.now().isoformat())
            params.append(task_id)
            
            query = f"UPDATE tasks SET {', '.join(updates)} WHERE id = ?"
            cursor.execute(query, params)
            conn.commit()
            
            if cursor.rowcount == 0:
                logger.warning(f"Task {task_id} not found for update")
                return None
            
            logger.info(f"Task {task_id} updated successfully")
            return get_task_by_id(task_id)
    except Exception as e:
        logger.error(f"Error updating task {task_id}: {str(e)}")
        raise


def delete_task(task_id):
    """Delete a task"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
            conn.commit()
            
            if cursor.rowcount == 0:
                logger.warning(f"Task {task_id} not found for deletion")
                return False
            
            logger.info(f"Task {task_id} deleted successfully")
            return True
    except Exception as e:
        logger.error(f"Error deleting task {task_id}: {str(e)}")
        raise


# Initialize database on module load
init_db()