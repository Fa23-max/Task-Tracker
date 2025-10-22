"""
Simple test script to verify the Task Tracker functionality
"""
import requests
import json
import time
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_BASE_URL = f"http://{os.getenv('API_HOST', '127.0.0.1')}:{os.getenv('API_PORT', 8000)}"

def test_api_connection():
    """Test if the API is running"""
    try:
        response = requests.get(f"{API_BASE_URL}/")
        if response.status_code == 200:
            print("✅ API is running")
            return True
        else:
            print("❌ API is not responding correctly")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to API. Make sure the server is running.")
        return False

def test_create_task():
    """Test creating a task"""
    try:
        data = {"description": "Test task", "status": "todo"}
        response = requests.post(f"{API_BASE_URL}/tasks/", json=data)
        if response.status_code == 200:
            task = response.json()
            print(f"✅ Task created successfully (ID: {task['id']})")
            return task['id']
        else:
            print(f"❌ Failed to create task: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Error creating task: {str(e)}")
        return None

def test_get_tasks():
    """Test getting all tasks"""
    try:
        response = requests.get(f"{API_BASE_URL}/tasks/")
        if response.status_code == 200:
            tasks = response.json()
            print(f"✅ Retrieved {len(tasks)} tasks")
            return tasks
        else:
            print(f"❌ Failed to get tasks: {response.text}")
            return []
    except Exception as e:
        print(f"❌ Error getting tasks: {str(e)}")
        return []

def test_update_task(task_id):
    """Test updating a task"""
    try:
        data = {"description": "Updated test task"}
        response = requests.put(f"{API_BASE_URL}/tasks/{task_id}", json=data)
        if response.status_code == 200:
            print(f"✅ Task {task_id} updated successfully")
            return True
        else:
            print(f"❌ Failed to update task: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error updating task: {str(e)}")
        return False

def test_mark_in_progress(task_id):
    """Test marking a task as in progress"""
    try:
        response = requests.patch(f"{API_BASE_URL}/tasks/{task_id}/mark-in-progress")
        if response.status_code == 200:
            print(f"✅ Task {task_id} marked as in progress")
            return True
        else:
            print(f"❌ Failed to mark task as in progress: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error marking task as in progress: {str(e)}")
        return False

def test_mark_done(task_id):
    """Test marking a task as done"""
    try:
        response = requests.patch(f"{API_BASE_URL}/tasks/{task_id}/mark-done")
        if response.status_code == 200:
            print(f"✅ Task {task_id} marked as done")
            return True
        else:
            print(f"❌ Failed to mark task as done: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error marking task as done: {str(e)}")
        return False

def test_delete_task(task_id):
    """Test deleting a task"""
    try:
        response = requests.delete(f"{API_BASE_URL}/tasks/{task_id}")
        if response.status_code == 200:
            print(f"✅ Task {task_id} deleted successfully")
            return True
        else:
            print(f"❌ Failed to delete task: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error deleting task: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing Task Tracker API...")
    print("=" * 50)
    
    # Test API connection
    if not test_api_connection():
        print("\n❌ API is not running. Please start the server with: python main.py")
        return
    
    print("\n📝 Testing task operations...")
    
    # Test creating a task
    task_id = test_create_task()
    if not task_id:
        print("❌ Cannot continue tests without a valid task ID")
        return
    
    # Test getting tasks
    test_get_tasks()
    
    # Test updating a task
    test_update_task(task_id)
    
    # Test marking as in progress
    test_mark_in_progress(task_id)
    
    # Test marking as done
    test_mark_done(task_id)
    
    # Test deleting a task
    test_delete_task(task_id)
    
    print("\n🎉 All tests completed!")
    print("\nTo use the CLI, run:")
    print("python task-cli --help")

if __name__ == "__main__":
    main()
