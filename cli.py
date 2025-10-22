"""
Command Line Interface for Task Tracker
"""
import click
import requests
import json
import sys
from datetime import datetime
from typing import Optional
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API configuration
API_BASE_URL = f"http://{os.getenv('API_HOST', '127.0.0.1')}:{os.getenv('API_PORT', 8000)}"

class TaskTrackerCLI:
    """CLI class for Task Tracker"""
    
    def __init__(self):
        self.base_url = API_BASE_URL
    
    def _make_request(self, method: str, endpoint: str, data: Optional[dict] = None) -> dict:
        """Make HTTP request to API"""
        url = f"{self.base_url}{endpoint}"
        try:
            if method.upper() == "GET":
                response = requests.get(url)
            elif method.upper() == "POST":
                response = requests.post(url, json=data)
            elif method.upper() == "PUT":
                response = requests.put(url, json=data)
            elif method.upper() == "PATCH":
                response = requests.patch(url)
            elif method.upper() == "DELETE":
                response = requests.delete(url)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
            
            response.raise_for_status()
            return response.json()
        except requests.exceptions.ConnectionError:
            click.echo("Error: Cannot connect to the API server. Make sure the server is running.", err=True)
            sys.exit(1)
        except requests.exceptions.HTTPError as e:
            error_detail = "Unknown error"
            try:
                error_response = e.response.json()
                error_detail = error_response.get("detail", "Unknown error")
            except:
                error_detail = str(e)
            click.echo(f"Error: {error_detail}", err=True)
            sys.exit(1)
        except Exception as e:
            click.echo(f"Error: {str(e)}", err=True)
            sys.exit(1)
    
    def add_task(self, description: str) -> None:
        """Add a new task"""
        data = {"description": description, "status": "todo"}
        result = self._make_request("POST", "/tasks/", data)
        click.echo(f"Task added successfully (ID: {result['id']})")
    
    def update_task(self, task_id: int, description: str) -> None:
        """Update a task"""
        data = {"description": description}
        result = self._make_request("PUT", f"/tasks/{task_id}", data)
        click.echo(f"Task {task_id} updated successfully")
    
    def delete_task(self, task_id: int) -> None:
        """Delete a task"""
        self._make_request("DELETE", f"/tasks/{task_id}")
        click.echo(f"Task {task_id} deleted successfully")
    
    def mark_in_progress(self, task_id: int) -> None:
        """Mark a task as in progress"""
        self._make_request("PATCH", f"/tasks/{task_id}/mark-in-progress")
        click.echo(f"Task {task_id} marked as in progress")
    
    def mark_done(self, task_id: int) -> None:
        """Mark a task as done"""
        self._make_request("PATCH", f"/tasks/{task_id}/mark-done")
        click.echo(f"Task {task_id} marked as done")
    
    def list_tasks(self, status: Optional[str] = None) -> None:
        """List tasks"""
        endpoint = "/tasks/"
        if status:
            endpoint += f"?status={status}"
        
        tasks = self._make_request("GET", endpoint)
        
        if not tasks:
            click.echo("No tasks found.")
            return
        
        # Format and display tasks
        click.echo("\nTasks:")
        click.echo("-" * 80)
        for task in tasks:
            status_emoji = {
                "todo": "📝",
                "in-progress": "🔄", 
                "done": "✅"
            }.get(task["status"], "❓")
            
            created_at = datetime.fromisoformat(task["created_at"].replace("Z", "+00:00"))
            updated_at = datetime.fromisoformat(task["updated_at"].replace("Z", "+00:00"))
            
            click.echo(f"ID: {task['id']} | {status_emoji} {task['status'].upper()}")
            click.echo(f"Description: {task['description']}")
            click.echo(f"Created: {created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            click.echo(f"Updated: {updated_at.strftime('%Y-%m-%d %H:%M:%S')}")
            click.echo("-" * 80)

# Initialize CLI instance
cli = TaskTrackerCLI()

@click.group()
def task_cli():
    """Task Tracker CLI - Manage your tasks efficiently"""
    pass

@task_cli.command()
@click.argument('description')
def add(description):
    """Add a new task"""
    cli.add_task(description)

@task_cli.command()
@click.argument('task_id', type=int)
@click.argument('description')
def update(task_id, description):
    """Update a task"""
    cli.update_task(task_id, description)

@task_cli.command()
@click.argument('task_id', type=int)
def delete(task_id):
    """Delete a task"""
    cli.delete_task(task_id)

@task_cli.command()
@click.argument('task_id', type=int)
def mark_in_progress(task_id):
    """Mark a task as in progress"""
    cli.mark_in_progress(task_id)

@task_cli.command()
@click.argument('task_id', type=int)
def mark_done(task_id):
    """Mark a task as done"""
    cli.mark_done(task_id)

@task_cli.command()
@click.argument('status', required=False, type=click.Choice(['todo', 'in-progress', 'done']))
def list(status):
    """List all tasks or filter by status (todo, in-progress, done)"""
    cli.list_tasks(status)

if __name__ == '__main__':
    task_cli()
