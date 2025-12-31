from django.apps import AppConfig
from django.db import connection
import logging

logging.basicConfig(level=logging.INFO)


class TasksConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'tasks'

    def ready(self):
        # Ensure tasks table exists (use raw SQL; avoid ORM/migrations per requirements)
        create_sql = '''
        CREATE TABLE IF NOT EXISTS tasks (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(255) NOT NULL,
            description TEXT,
            due_date DATETIME NULL,
            status VARCHAR(50) NOT NULL DEFAULT 'pending'
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        '''
        try:
            with connection.cursor() as cursor:
                cursor.execute(create_sql)
            logging.info("Ensured tasks table exists")
        except Exception as e:
            logging.error(f"Could not ensure tasks table: {e}")
