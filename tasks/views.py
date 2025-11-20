import json
import logging
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.shortcuts import render
from . import database

logger = logging.getLogger('tasks')


def task_list_view(request):
    """Render the task list page"""
    try:
        tasks = database.get_all_tasks()
        return render(request, 'tasks/task_list.html', {'tasks': tasks})
    except Exception as e:
        logger.error(f"Error rendering task list: {str(e)}")
        return render(request, 'tasks/task_list.html', {
            'tasks': [],
            'error': 'Failed to load tasks'
        })


def add_task_view(request):
    """Render the add task page"""
    return render(request, 'tasks/add_task.html')


@csrf_exempt
@require_http_methods(["POST"])
def create_task_api(request):
    """API endpoint to create a new task"""
    try:
        data = json.loads(request.body)
        
        # Validate required fields
        if not data.get('title'):
            logger.warning("Task creation failed: title is required")
            return JsonResponse({
                'error': 'Title is required'
            }, status=400)
        
        task = database.create_task(
            title=data.get('title'),
            description=data.get('description', ''),
            due_date=data.get('due_date', ''),
            status=data.get('status', 'pending')
        )
        
        return JsonResponse({
            'message': 'Task created successfully',
            'task': task
        }, status=201)
        
    except json.JSONDecodeError:
        logger.error("Invalid JSON in request body")
        return JsonResponse({
            'error': 'Invalid JSON'
        }, status=400)
    except Exception as e:
        logger.error(f"Error creating task: {str(e)}")
        return JsonResponse({
            'error': 'Internal server error'
        }, status=500)


@require_http_methods(["GET"])
def get_tasks_api(request):
    """API endpoint to retrieve all tasks"""
    try:
        tasks = database.get_all_tasks()
        return JsonResponse({
            'tasks': tasks,
            'count': len(tasks)
        }, status=200)
    except Exception as e:
        logger.error(f"Error retrieving tasks: {str(e)}")
        return JsonResponse({
            'error': 'Internal server error'
        }, status=500)


@require_http_methods(["GET"])
def get_task_api(request, task_id):
    """API endpoint to retrieve a single task"""
    try:
        task = database.get_task_by_id(task_id)
        
        if not task:
            return JsonResponse({
                'error': 'Task not found'
            }, status=404)
        
        return JsonResponse({
            'task': task
        }, status=200)
    except Exception as e:
        logger.error(f"Error retrieving task {task_id}: {str(e)}")
        return JsonResponse({
            'error': 'Internal server error'
        }, status=500)


@csrf_exempt
@require_http_methods(["PUT", "PATCH"])
def update_task_api(request, task_id):
    """API endpoint to update a task"""
    try:
        data = json.loads(request.body)
        
        task = database.update_task(
            task_id=task_id,
            title=data.get('title'),
            description=data.get('description'),
            due_date=data.get('due_date'),
            status=data.get('status')
        )
        
        if not task:
            return JsonResponse({
                'error': 'Task not found'
            }, status=404)
        
        return JsonResponse({
            'message': 'Task updated successfully',
            'task': task
        }, status=200)
        
    except json.JSONDecodeError:
        logger.error("Invalid JSON in request body")
        return JsonResponse({
            'error': 'Invalid JSON'
        }, status=400)
    except Exception as e:
        logger.error(f"Error updating task {task_id}: {str(e)}")
        return JsonResponse({
            'error': 'Internal server error'
        }, status=500)


@csrf_exempt
@require_http_methods(["DELETE"])
def delete_task_api(request, task_id):
    """API endpoint to delete a task"""
    try:
        success = database.delete_task(task_id)
        
        if not success:
            return JsonResponse({
                'error': 'Task not found'
            }, status=404)
        
        return JsonResponse({
            'message': 'Task deleted successfully'
        }, status=200)
    except Exception as e:
        logger.error(f"Error deleting task {task_id}: {str(e)}")
        return JsonResponse({
            'error': 'Internal server error'
        }, status=500)

