# Task Manager - Streamlit + FastAPI Demo

A comprehensive web application demonstrating the integration between **Streamlit** (frontend) and **FastAPI** (backend) with database persistence.

## 🏗️ Architecture

- **Frontend**: Streamlit (Python web framework for data apps)
- **Backend**: FastAPI (Modern, fast Python web framework for building APIs)
- **Database**: SQLite (easily replaceable with MySQL/PostgreSQL)
- **Communication**: RESTful APIs with JSON data exchange

## 📋 Features

### Task Management
- ✅ Create, read, update, and delete tasks
- 🏷️ Set task priorities (High, Medium, Low)
- ✔️ Mark tasks as completed/pending
- 🔍 Search and filter tasks
- 📊 Task completion statistics

### User Management
- 👤 Create, read, update, and delete users
- 📧 Email validation and uniqueness
- 🟢 Activate/deactivate users
- 📈 User activity statistics

### API Features
- 🚀 RESTful API design
- 📖 Automatic interactive documentation (Swagger UI)
- ✅ Data validation with Pydantic
- 🔒 Error handling and status codes
- 📊 Statistics and health check endpoints

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package installer)

### Installation

1. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Start both backend and frontend**:
   
   **Backend (FastAPI)**:
   ```bash
   python3 -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
   ```
   
   **Frontend (Streamlit)**:
   ```bash
   streamlit run streamlit_app.py --server.port 8501 --server.address 0.0.0.0
   ```

### 🌐 Access Points

- **Streamlit App**: http://localhost:8501
- **FastAPI Swagger Docs**: http://localhost:8000/docs
- **FastAPI ReDoc**: http://localhost:8000/redoc
- **API Base URL**: http://localhost:8000

## 📡 API Endpoints

### Tasks
- `GET /api/tasks` - Get all tasks
- `GET /api/tasks/{id}` - Get specific task
- `POST /api/tasks` - Create new task
- `PUT /api/tasks/{id}` - Update task
- `DELETE /api/tasks/{id}` - Delete task

### Users
- `GET /api/users` - Get all users
- `GET /api/users/{id}` - Get specific user
- `POST /api/users` - Create new user
- `PUT /api/users/{id}` - Update user
- `DELETE /api/users/{id}` - Delete user

### System
- `GET /health` - Health check
- `GET /api/stats` - Application statistics

## 🗄️ Database Schema

### Tasks Table
```sql
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    priority VARCHAR(50) DEFAULT 'Medium',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## 🔧 Configuration

### Database Configuration
By default, the application uses SQLite. To use MySQL:

1. Update `backend/database.py`:
   ```python
   DATABASE_URL = "mysql://username:password@localhost/database_name"
   ```

2. Install MySQL dependencies:
   ```bash
   pip install mysql-connector-python
   ```

### Environment Variables
Create a `.env` file for production:
```env
DATABASE_URL=sqlite:///./tasks.db
API_BASE_URL=http://localhost:8000
STREAMLIT_SERVER_PORT=8501
FASTAPI_SERVER_PORT=8000
```

## 📚 Learning Objectives

This demo helps you understand:

1. **API Design**: RESTful principles and HTTP methods
2. **Data Flow**: How data flows between frontend and backend
3. **Error Handling**: Proper error handling and user feedback
4. **Database Integration**: ORM usage with SQLAlchemy
5. **Modern Python**: Async/await, type hints, and modern frameworks
6. **Documentation**: Auto-generated API docs with FastAPI
7. **UI/UX**: Creating interactive web interfaces with Streamlit

## 🛠️ Technical Details

### Frontend (Streamlit)
- **API Client**: Custom class for API communication
- **State Management**: Streamlit session state
- **UI Components**: Forms, tables, filters, and statistics
- **Error Handling**: User-friendly error messages

### Backend (FastAPI)
- **CRUD Operations**: Complete Create, Read, Update, Delete
- **Data Validation**: Pydantic models for request/response
- **Database**: SQLAlchemy ORM with relationship mapping
- **Documentation**: Automatic OpenAPI/Swagger generation
- **CORS**: Cross-Origin Resource Sharing enabled

### Database
- **Models**: SQLAlchemy declarative models
- **Migrations**: Automatic table creation
- **Relationships**: Foreign keys and constraints
- **Indexing**: Optimized queries with indexes

## 🔍 Testing the Application

1. **Start the application** using `npm run dev`
2. **Open Streamlit** at http://localhost:8501
3. **Check API status** in the sidebar
4. **Create some users** in the Users section
5. **Add tasks** in the Tasks section
6. **Test CRUD operations**: Create, edit, delete items
7. **View statistics** on the Overview page
8. **Explore API docs** at http://localhost:8000/docs

## 🚨 Troubleshooting

### Common Issues

**API Connection Error**:
- Ensure both frontend and backend are running
- Check ports 8000 (FastAPI) and 8501 (Streamlit) are available
- Verify the API base URL in the frontend

**Database Issues**:
- SQLite database will be created automatically
- For MySQL, ensure the server is running and credentials are correct
- Check file permissions for SQLite database

**Package Installation**:
- Use a virtual environment: `python -m venv venv`
- Activate it: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
- Install packages: `pip install -r requirements.txt`

## 🎯 Next Steps

To extend this application:

1. **Add Authentication**: Implement user login/logout
2. **Add Validation**: Client-side and server-side validation
3. **Add Pagination**: Handle large datasets
4. **Add Real-time Updates**: WebSocket integration
5. **Add File Upload**: Handle file attachments
6. **Add Testing**: Unit and integration tests
7. **Add Deployment**: Docker containers and cloud deployment

## 📝 License

This project is for educational purposes and demonstrates best practices for building modern web applications with Python.
