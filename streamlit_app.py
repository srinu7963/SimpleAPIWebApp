import streamlit as st
from frontend.api_client import APIClient
from frontend.pages.tasks import render_tasks_page
from frontend.pages.users import render_users_page

# Configure Streamlit page
st.set_page_config(
    page_title="Task Manager - Streamlit + FastAPI Demo",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 0.5rem;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .status-box {
        padding: 0.5rem;
        border-radius: 0.25rem;
        text-align: center;
        margin: 0.25rem;
    }
    
    .status-success {
        background-color: #d4edda;
        color: #155724;
        border: 1px solid #c3e6cb;
    }
    
    .status-error {
        background-color: #f8d7da;
        color: #721c24;
        border: 1px solid #f5c6cb;
    }
    
    .api-info {
        background-color: #f8f9fa;
        padding: 1rem;
        border-left: 4px solid #007bff;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Main header
    st.markdown("""
    <div class="main-header">
        <h1>📝 Task Manager - Streamlit + FastAPI Integration Demo</h1>
        <p>Complete CRUD operations with RESTful APIs</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize API client
    api = APIClient()
    
    # Sidebar navigation
    st.sidebar.title("🚀 Navigation")
    
    # API Status Check
    st.sidebar.subheader("🔌 API Status")
    health = api.health_check()
    
    if health:
        st.sidebar.markdown(
            '<div class="status-box status-success">✅ API Connected</div>',
            unsafe_allow_html=True
        )
    else:
        st.sidebar.markdown(
            '<div class="status-box status-error">❌ API Disconnected</div>',
            unsafe_allow_html=True
        )
        st.sidebar.warning("Make sure FastAPI server is running on http://localhost:8000")
    
    # Navigation menu
    page = st.sidebar.selectbox(
        "Choose a page:",
        ["🏠 Overview", "📝 Tasks", "👥 Users", "📚 API Documentation"],
        key="main_navigation"
    )
    
    # Render selected page
    if page == "🏠 Overview":
        render_overview_page(api)
    elif page == "📝 Tasks":
        render_tasks_page()
    elif page == "👥 Users":
        render_users_page()
    elif page == "📚 API Documentation":
        render_api_docs_page()

def render_overview_page(api):
    st.title("🏠 Application Overview")
    
    # Application description
    st.markdown("""
    ## Welcome to the Task Manager Demo!
    
    This application demonstrates the integration between **Streamlit** (frontend) and **FastAPI** (backend) 
    with a SQLite database for persistent storage.
    
    ### 🏗️ Architecture
    - **Frontend**: Streamlit (Python web framework)
    - **Backend**: FastAPI (Python REST API framework)
    - **Database**: SQLite (easily replaceable with MySQL/PostgreSQL)
    - **Communication**: HTTP REST APIs with JSON data exchange
    """)
    
    # API endpoints information
    st.markdown("""
    <div class="api-info">
        <h3>🔗 Available API Endpoints</h3>
        <p><strong>Base URL:</strong> http://localhost:8000</p>
        <ul>
            <li><code>GET /api/tasks</code> - Get all tasks</li>
            <li><code>POST /api/tasks</code> - Create new task</li>
            <li><code>PUT /api/tasks/{id}</code> - Update task</li>
            <li><code>DELETE /api/tasks/{id}</code> - Delete task</li>
            <li><code>GET /api/users</code> - Get all users</li>
            <li><code>POST /api/users</code> - Create new user</li>
            <li><code>PUT /api/users/{id}</code> - Update user</li>
            <li><code>DELETE /api/users/{id}</code> - Delete user</li>
            <li><code>GET /api/stats</code> - Get application statistics</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Statistics dashboard
    st.subheader("📊 Application Statistics")
    
    stats = api.get_stats()
    if stats:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📝 Task Statistics")
            if 'tasks' in stats:
                task_stats = stats['tasks']
                st.metric("Total Tasks", task_stats.get('total', 0))
                st.metric("Completed Tasks", task_stats.get('completed', 0))
                st.metric("Pending Tasks", task_stats.get('pending', 0))
        
        with col2:
            st.subheader("👥 User Statistics")
            if 'users' in stats:
                user_stats = stats['users']
                st.metric("Total Users", user_stats.get('total', 0))
                st.metric("Active Users", user_stats.get('active', 0))
                st.metric("Inactive Users", user_stats.get('inactive', 0))
    else:
        st.warning("Unable to fetch statistics. Make sure the API server is running.")
    
    # Quick actions
    st.subheader("🚀 Quick Actions")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.rerun()
    
    with col2:
        if st.button("📝 Go to Tasks", use_container_width=True):
            st.session_state.main_navigation = "📝 Tasks"
            st.rerun()
    
    with col3:
        if st.button("👥 Go to Users", use_container_width=True):
            st.session_state.main_navigation = "👥 Users"
            st.rerun()

def render_api_docs_page():
    st.title("📚 API Documentation")
    
    st.markdown("""
    ## FastAPI Automatic Documentation
    
    FastAPI automatically generates interactive API documentation that you can access at:
    
    - **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
    - **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)
    
    ### 🔧 How to Test APIs
    
    1. **Start the FastAPI server** (see instructions below)
    2. **Visit the Swagger UI** at http://localhost:8000/docs
    3. **Click on any endpoint** to expand it
    4. **Click "Try it out"** to test the endpoint
    5. **Fill in parameters** and click "Execute"
    6. **View the response** with status code and data
    
    ### 🌐 API Integration in Streamlit
    
    This application uses the `requests` library to communicate with the FastAPI backend:
    
    ```python
    import requests
    
    # Example: Get all tasks
    response = requests.get("http://localhost:8000/api/tasks")
    tasks = response.json()
    
    # Example: Create a new task
    task_data = {
        "title": "New Task",
        "description": "Task description",
        "priority": "Medium"
    }
    response = requests.post("http://localhost:8000/api/tasks", json=task_data)
    new_task = response.json()
    ```
    
    ### 🔒 Error Handling
    
    The application includes comprehensive error handling:
    
    - **Connection errors**: When the API server is not running
    - **HTTP errors**: 404 (Not Found), 400 (Bad Request), etc.
    - **Validation errors**: Invalid data format or missing required fields
    - **Database errors**: Connection issues or constraint violations
    
    ### 🗄️ Database Models
    
    **Task Model:**
    ```python
    class Task:
        id: int
        title: str
        description: str (optional)
        completed: bool (default: False)
        priority: str (default: "Medium")
        created_at: datetime
        updated_at: datetime
    ```
    
    **User Model:**
    ```python
    class User:
        id: int
        name: str
        email: str (unique)
        is_active: bool (default: True)
        created_at: datetime
    ```
    """)
    
    # Connection test
    st.subheader("🧪 Test API Connection")
    
    if st.button("Test Connection"):
        api = APIClient()
        health = api.health_check()
        
        if health:
            st.success("✅ Successfully connected to FastAPI server!")
            st.json(health)
        else:
            st.error("❌ Could not connect to FastAPI server. Make sure it's running on http://localhost:8000")

if __name__ == "__main__":
    main()