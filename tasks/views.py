import json
import logging
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db import connection
from django.shortcuts import render

logger = logging.getLogger(__name__)

logging.basicConfig(level=logging.INFO)

@csrf_exempt
def create_task(request):
    if request.method != "POST":
        return JsonResponse({"error": "Method not allowed"}, status=405)
    try:
        data = json.loads(request.body)
        if "title" not in data:
            return JsonResponse({"error": "Title is required"}, status=400)
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO tasks (title, description, due_date, status) VALUES (%s,%s,%s,%s)",
                [
                    data["title"],
                    data.get("description", ""),
                    data.get("due_date"),
                    data.get("status", "pending"),
                ],
            )
            task_id = cursor.lastrowid
            cursor.execute("SELECT * FROM tasks WHERE id=%s", [task_id])
            columns = [col[0] for col in cursor.description]
            row = cursor.fetchone()
            task = dict(zip(columns, row))
        logging.info("Task created successfully")
        return JsonResponse(task, status=201)
    except Exception as e:
        logger.exception("Error creating task")
        return JsonResponse({"error": "Internal server error"}, status=500)


def get_tasks(request):
    if request.method != "GET":
        return JsonResponse({"error": "Method not allowed"}, status=405)
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM tasks")
        columns = [col[0] for col in cursor.description]
        tasks = [dict(zip(columns, row)) for row in cursor.fetchall()]
    return JsonResponse(tasks, safe=False)


def get_task(request, task_id):
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM tasks WHERE id=%s", [task_id])
        row = cursor.fetchone()
        if not row:
            return JsonResponse({"error": "Task not found"}, status=404)
        columns = [col[0] for col in cursor.description]
        task = dict(zip(columns, row))
    return JsonResponse(task)


@csrf_exempt
def update_task(request, task_id):
    if request.method != "PUT":
        return JsonResponse({"error": "Method not allowed"}, status=405)
    data = json.loads(request.body)
    with connection.cursor() as cursor:
        cursor.execute(
            "UPDATE tasks SET title=%s, description=%s, due_date=%s, status=%s WHERE id=%s",
            [
                data.get("title"),
                data.get("description"),
                data.get("due_date"),
                data.get("status"),
                task_id,
            ],
        )
        if cursor.rowcount == 0:
            return JsonResponse({"error": "Task not found"}, status=404)
        # return updated task
        cursor.execute("SELECT * FROM tasks WHERE id=%s", [task_id])
        columns = [col[0] for col in cursor.description]
        row = cursor.fetchone()
git        task = dict(zip(columns, row))
    return JsonResponse(task)


@csrf_exempt
def delete_task(request, task_id):
    if request.method != "DELETE":
        return JsonResponse({"error": "Method not allowed"}, status=405)
    with connection.cursor() as cursor:
        cursor.execute("DELETE FROM tasks WHERE id=%s", [task_id])
        if cursor.rowcount == 0:
            return JsonResponse({"error": "Task not found"}, status=404)
    return JsonResponse({"message": "Task deleted"})


def index(request):
    # Render the tasks UI which interacts with the JSON API
    return render(request, 'tasks/index.html')
