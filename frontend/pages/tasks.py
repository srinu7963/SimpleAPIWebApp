import streamlit as st
import pandas as pd
from datetime import datetime
from ..api_client import APIClient

def render_tasks_page():
    st.title("📝 Task Management")
    
    # Initialize API client
    api = APIClient()
    
    # Task management tabs
    tab1, tab2, tab3 = st.tabs(["📋 All Tasks", "➕ Create Task", "📊 Task Stats"])
    
    with tab1:
        st.subheader("Task List")
        
        # Fetch tasks
        tasks = api.get_tasks()
        
        if tasks:
            # Convert to DataFrame for better display
            df = pd.DataFrame(tasks)
            df['created_at'] = pd.to_datetime(df['created_at']).dt.strftime('%Y-%m-%d %H:%M')
            df['updated_at'] = pd.to_datetime(df['updated_at']).dt.strftime('%Y-%m-%d %H:%M')
            
            # Filter options
            col1, col2, col3 = st.columns(3)
            
            with col1:
                filter_status = st.selectbox(
                    "Filter by Status",
                    ["All", "Completed", "Pending"],
                    key="task_status_filter"
                )
            
            with col2:
                filter_priority = st.selectbox(
                    "Filter by Priority",
                    ["All", "High", "Medium", "Low"],
                    key="task_priority_filter"
                )
            
            with col3:
                search_term = st.text_input("Search tasks", key="task_search")
            
            # Apply filters
            filtered_df = df.copy()
            
            if filter_status != "All":
                completed = filter_status == "Completed"
                filtered_df = filtered_df[filtered_df['completed'] == completed]
            
            if filter_priority != "All":
                filtered_df = filtered_df[filtered_df['priority'] == filter_priority]
            
            if search_term:
                filtered_df = filtered_df[
                    filtered_df['title'].str.contains(search_term, case=False, na=False) |
                    filtered_df['description'].str.contains(search_term, case=False, na=False)
                ]
            
            # Display tasks
            for idx, task in filtered_df.iterrows():
                with st.expander(f"{'✅' if task['completed'] else '⏳'} {task['title']} - Priority: {task['priority']}"):
                    col1, col2 = st.columns([3, 1])
                    
                    with col1:
                        st.write(f"**Description:** {task['description'] or 'No description'}")
                        st.write(f"**Status:** {'Completed' if task['completed'] else 'Pending'}")
                        st.write(f"**Created:** {task['created_at']}")
                        st.write(f"**Updated:** {task['updated_at']}")
                    
                    with col2:
                        # Toggle completion
                        if st.button(
                            "Mark Complete" if not task['completed'] else "Mark Pending",
                            key=f"toggle_{task['id']}"
                        ):
                            result = api.update_task(task['id'], {"completed": not task['completed']})
                            if result:
                                st.success("Task updated!")
                                st.rerun()
                        
                        # Edit task
                        if st.button("Edit", key=f"edit_{task['id']}"):
                            st.session_state[f"edit_task_{task['id']}"] = True
                        
                        # Delete task
                        if st.button("Delete", key=f"delete_{task['id']}", type="secondary"):
                            if api.delete_task(task['id']):
                                st.success("Task deleted!")
                                st.rerun()
                    
                    # Edit form (conditional)
                    if st.session_state.get(f"edit_task_{task['id']}", False):
                        with st.form(f"edit_form_{task['id']}"):
                            new_title = st.text_input("Title", value=task['title'])
                            new_description = st.text_area("Description", value=task['description'] or "")
                            new_priority = st.selectbox("Priority", ["Low", "Medium", "High"], 
                                                      index=["Low", "Medium", "High"].index(task['priority']))
                            
                            col1, col2 = st.columns(2)
                            with col1:
                                if st.form_submit_button("Update Task"):
                                    update_data = {
                                        "title": new_title,
                                        "description": new_description,
                                        "priority": new_priority
                                    }
                                    result = api.update_task(task['id'], update_data)
                                    if result:
                                        st.success("Task updated successfully!")
                                        st.session_state[f"edit_task_{task['id']}"] = False
                                        st.rerun()
                            
                            with col2:
                                if st.form_submit_button("Cancel"):
                                    st.session_state[f"edit_task_{task['id']}"] = False
                                    st.rerun()
        else:
            st.info("No tasks found. Create your first task!")
    
    with tab2:
        st.subheader("Create New Task")
        
        with st.form("create_task_form"):
            title = st.text_input("Task Title*", placeholder="Enter task title")
            description = st.text_area("Description", placeholder="Enter task description (optional)")
            priority = st.selectbox("Priority", ["Low", "Medium", "High"], index=1)
            
            if st.form_submit_button("Create Task"):
                if title:
                    task_data = {
                        "title": title,
                        "description": description if description else None,
                        "priority": priority
                    }
                    
                    result = api.create_task(task_data)
                    if result:
                        st.success("✅ Task created successfully!")
                        st.rerun()
                else:
                    st.error("Please enter a task title")
    
    with tab3:
        st.subheader("Task Statistics")
        
        stats = api.get_stats()
        if stats and 'tasks' in stats:
            task_stats = stats['tasks']
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Total Tasks", task_stats['total'])
            
            with col2:
                st.metric("Completed", task_stats['completed'])
            
            with col3:
                st.metric("Pending", task_stats['pending'])
            
            # Progress bar
            if task_stats['total'] > 0:
                completion_rate = (task_stats['completed'] / task_stats['total']) * 100
                st.progress(completion_rate / 100)
                st.write(f"Completion Rate: {completion_rate:.1f}%")
        else:
            st.info("No statistics available")