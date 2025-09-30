import requests
import streamlit as st
from typing import List, Dict, Any, Optional

class APIClient:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
    
    def _make_request(self, method: str, endpoint: str, data: Optional[Dict] = None) -> Dict[str, Any]:
        """Make HTTP request to API"""
        url = f"{self.base_url}{endpoint}"
        
        try:
            if method == "GET":
                response = requests.get(url)
            elif method == "POST":
                response = requests.post(url, json=data)
            elif method == "PUT":
                response = requests.put(url, json=data)
            elif method == "DELETE":
                response = requests.delete(url)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
            
            response.raise_for_status()
            return response.json()
        
        except requests.exceptions.ConnectionError:
            st.error("❌ Cannot connect to API server. Make sure the backend is running on http://localhost:8000")
            return {}
        except requests.exceptions.HTTPError as e:
            st.error(f"❌ API Error: {e.response.status_code} - {e.response.text}")
            return {}
        except Exception as e:
            st.error(f"❌ Unexpected error: {str(e)}")
            return {}
    
    # Task API methods
    def get_tasks(self) -> List[Dict[str, Any]]:
        """Get all tasks"""
        result = self._make_request("GET", "/api/tasks")
        return result if isinstance(result, list) else []
    
    def get_task(self, task_id: int) -> Dict[str, Any]:
        """Get a specific task"""
        return self._make_request("GET", f"/api/tasks/{task_id}")
    
    def create_task(self, task_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new task"""
        return self._make_request("POST", "/api/tasks", task_data)
    
    def update_task(self, task_id: int, task_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update an existing task"""
        return self._make_request("PUT", f"/api/tasks/{task_id}", task_data)
    
    def delete_task(self, task_id: int) -> Dict[str, Any]:
        """Delete a task"""
        return self._make_request("DELETE", f"/api/tasks/{task_id}")
    
    # User API methods
    def get_users(self) -> List[Dict[str, Any]]:
        """Get all users"""
        result = self._make_request("GET", "/api/users")
        return result if isinstance(result, list) else []
    
    def get_user(self, user_id: int) -> Dict[str, Any]:
        """Get a specific user"""
        return self._make_request("GET", f"/api/users/{user_id}")
    
    def create_user(self, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new user"""
        return self._make_request("POST", "/api/users", user_data)
    
    def update_user(self, user_id: int, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """Update an existing user"""
        return self._make_request("PUT", f"/api/users/{user_id}", user_data)
    
    def delete_user(self, user_id: int) -> Dict[str, Any]:
        """Delete a user"""
        return self._make_request("DELETE", f"/api/users/{user_id}")
    
    # Statistics API method
    def get_stats(self) -> Dict[str, Any]:
        """Get application statistics"""
        return self._make_request("GET", "/api/stats")
    
    # Health check
    def health_check(self) -> Dict[str, Any]:
        """Check API health"""
        return self._make_request("GET", "/health")