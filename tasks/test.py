import pytest
import json
import os
import sqlite3
from django.test import Client
from tasks import database

# Setup test database
TEST_DB = 'test_db.sqlite3'


@pytest.fixture(autouse=True)
def setup_test_db():
    """Setup and teardown test database"""
    # Backup original DB path
    original_db = database.DB_PATH
    database.DB_PATH = TEST_DB
    
    # Initialize test database
    database.init_db()
    
    yield
    
    # Cleanup
    database.DB_PATH = original_db
    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)


@pytest.fixture
def client():
    """Django test client fixture"""
    return Client()


@pytest.fixture
def sample_task():
    """Create a sample task for testing"""
    return database.create_task(
        title="Test Task",
        description="Test Description",
        due_date="2025-12-31",
        status="pending"
    )


# Database Layer Tests
class TestDatabase:
    
    def test_create_task(self):
        """Test creating a new task"""
        task = database.create_task(
            title="Buy groceries",
            description="Milk, bread, eggs",
            due_date="2025-11-25",
            status="pending"
        )
        
        assert task is not None
        assert task['title'] == "Buy groceries"
        assert task['description'] == "Milk, bread, eggs"
        assert task['status'] == "pending"
        assert 'id' in task
    
    def test_get_all_tasks(self):
        """Test retrieving all tasks"""
        # Create multiple tasks
        database.create_task("Task 1", "Description 1", "2025-11-25")
        database.create_task("Task 2", "Description 2", "2025-11-26")
        
        tasks = database.get_all_tasks()
        
        assert len(tasks) >= 2
        assert all('id' in task for task in tasks)
    
    def test_get_task_by_id(self, sample_task):
        """Test retrieving a single task by ID"""
        task = database.get_task_by_id(sample_task['id'])
        
        assert task is not None
        assert task['id'] == sample_task['id']
        assert task['title'] == "Test Task"
    
    def test_get_nonexistent_task(self):
        """Test retrieving a task that doesn't exist"""
        task = database.get_task_by_id(99999)
        assert task is None
    
    def test_update_task(self, sample_task):
        """Test updating a task"""
        updated = database.update_task(
            task_id=sample_task['id'],
            title="Updated Title",
            status="completed"
        )
        
        assert updated is not None
        assert updated['title'] == "Updated Title"
        assert updated['status'] == "completed"
        assert updated['description'] == sample_task['description']
    
    def test_update_nonexistent_task(self):
        """Test updating a task that doesn't exist"""
        result = database.update_task(99999, title="Test")
        assert result is None
    
    def test_delete_task(self, sample_task):
        """Test deleting a task"""
        success = database.delete_task(sample_task['id'])
        assert success is True
        
        # Verify task is deleted
        task = database.get_task_by_id(sample_task['id'])
        assert task is None
    
    def test_delete_nonexistent_task(self):
        """Test deleting a task that doesn't exist"""
        success = database.delete_task(99999)
        assert success is False


# API Endpoint Tests
class TestAPIEndpoints:
    
    def test_create_task_api(self, client):
        """Test POST /api/tasks/create/"""
        response = client.post(
            '/api/tasks/create/',
            data=json.dumps({
                'title': 'API Test Task',
                'description': 'Testing API',
                'due_date': '2025-12-01',
                'status': 'pending'
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 201
        data = json.loads(response.content)
        assert 'task' in data
        assert data['task']['title'] == 'API Test Task'
    
    def test_create_task_without_title(self, client):
        """Test creating task without required title"""
        response = client.post(
            '/api/tasks/create/',
            data=json.dumps({
                'description': 'No title'
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = json.loads(response.content)
        assert 'error' in data
    
    def test_create_task_invalid_json(self, client):
        """Test creating task with invalid JSON"""
        response = client.post(
            '/api/tasks/create/',
            data='invalid json',
            content_type='application/json'
        )
        
        assert response.status_code == 400
    
    def test_get_tasks_api(self, client, sample_task):
        """Test GET /api/tasks/"""
        response = client.get('/api/tasks/')
        
        assert response.status_code == 200
        data = json.loads(response.content)
        assert 'tasks' in data
        assert 'count' in data
        assert data['count'] >= 1
    
    def test_get_single_task_api(self, client, sample_task):
        """Test GET /api/tasks/<id>/"""
        response = client.get(f'/api/tasks/{sample_task["id"]}/')
        
        assert response.status_code == 200
        data = json.loads(response.content)
        assert 'task' in data
        assert data['task']['id'] == sample_task['id']
    
    def test_get_nonexistent_task_api(self, client):
        """Test getting a task that doesn't exist"""
        response = client.get('/api/tasks/99999/')
        
        assert response.status_code == 404
        data = json.loads(response.content)
        assert 'error' in data
    
    def test_update_task_api(self, client, sample_task):
        """Test PUT /api/tasks/<id>/update/"""
        response = client.put(
            f'/api/tasks/{sample_task["id"]}/update/',
            data=json.dumps({
                'title': 'Updated via API',
                'status': 'completed'
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.content)
        assert data['task']['title'] == 'Updated via API'
        assert data['task']['status'] == 'completed'
    
    def test_update_nonexistent_task_api(self, client):
        """Test updating a task that doesn't exist"""
        response = client.put(
            '/api/tasks/99999/update/',
            data=json.dumps({'title': 'Test'}),
            content_type='application/json'
        )
        
        assert response.status_code == 404
    
    def test_delete_task_api(self, client, sample_task):
        """Test DELETE /api/tasks/<id>/delete/"""
        response = client.delete(f'/api/tasks/{sample_task["id"]}/delete/')
        
        assert response.status_code == 200
        data = json.loads(response.content)
        assert 'message' in data
        
        # Verify deletion
        verify = client.get(f'/api/tasks/{sample_task["id"]}/')
        assert verify.status_code == 404
    
    def test_delete_nonexistent_task_api(self, client):
        """Test deleting a task that doesn't exist"""
        response = client.delete('/api/tasks/99999/delete/')
        
        assert response.status_code == 404


# View Tests
class TestViews:
    
    def test_task_list_view(self, client):
        """Test task list page renders correctly"""
        response = client.get('/')
        
        assert response.status_code == 200
        assert b'My To-Do List' in response.content
    
    def test_add_task_view(self, client):
        """Test add task page renders correctly"""
        response = client.get('/add/')
        
        assert response.status_code == 200
        assert b'Add New Task' in response.content


# Integration Tests
class TestIntegration:
    
    def test_complete_workflow(self, client):
        """Test complete CRUD workflow"""
        # Create task
        create_response = client.post(
            '/api/tasks/create/',
            data=json.dumps({
                'title': 'Integration Test',
                'description': 'Full workflow test',
                'due_date': '2025-12-31',
                'status': 'pending'
            }),
            content_type='application/json'
        )
        assert create_response.status_code == 201
        task_id = json.loads(create_response.content)['task']['id']
        
        # Read task
        read_response = client.get(f'/api/tasks/{task_id}/')
        assert read_response.status_code == 200
        
        # Update task
        update_response = client.put(
            f'/api/tasks/{task_id}/update/',
            data=json.dumps({'status': 'completed'}),
            content_type='application/json'
        )
        assert update_response.status_code == 200
        assert json.loads(update_response.content)['task']['status'] == 'completed'
        
        # Delete task
        delete_response = client.delete(f'/api/tasks/{task_id}/delete/')
        assert delete_response.status_code == 200
        
        # Verify deletion
        verify_response = client.get(f'/api/tasks/{task_id}/')
        assert verify_response.status_code == 404


if __name__ == '__main__':
    pytest.main([__file__, '-v'])