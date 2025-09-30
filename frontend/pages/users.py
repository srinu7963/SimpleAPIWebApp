import streamlit as st
import pandas as pd
from datetime import datetime
from ..api_client import APIClient

def render_users_page():
    st.title("👥 User Management")
    
    # Initialize API client
    api = APIClient()
    
    # User management tabs
    tab1, tab2, tab3 = st.tabs(["📋 All Users", "➕ Create User", "📊 User Stats"])
    
    with tab1:
        st.subheader("User List")
        
        # Fetch users
        users = api.get_users()
        
        if users:
            # Convert to DataFrame for better display
            df = pd.DataFrame(users)
            df['created_at'] = pd.to_datetime(df['created_at']).dt.strftime('%Y-%m-%d %H:%M')
            
            # Filter options
            col1, col2 = st.columns(2)
            
            with col1:
                filter_status = st.selectbox(
                    "Filter by Status",
                    ["All", "Active", "Inactive"],
                    key="user_status_filter"
                )
            
            with col2:
                search_term = st.text_input("Search users", key="user_search")
            
            # Apply filters
            filtered_df = df.copy()
            
            if filter_status != "All":
                active = filter_status == "Active"
                filtered_df = filtered_df[filtered_df['is_active'] == active]
            
            if search_term:
                filtered_df = filtered_df[
                    filtered_df['name'].str.contains(search_term, case=False, na=False) |
                    filtered_df['email'].str.contains(search_term, case=False, na=False)
                ]
            
            # Display users
            for idx, user in filtered_df.iterrows():
                with st.expander(f"{'✅' if user['is_active'] else '❌'} {user['name']} - {user['email']}"):
                    col1, col2 = st.columns([3, 1])
                    
                    with col1:
                        st.write(f"**Name:** {user['name']}")
                        st.write(f"**Email:** {user['email']}")
                        st.write(f"**Status:** {'Active' if user['is_active'] else 'Inactive'}")
                        st.write(f"**Created:** {user['created_at']}")
                    
                    with col2:
                        # Toggle active status
                        if st.button(
                            "Deactivate" if user['is_active'] else "Activate",
                            key=f"toggle_user_{user['id']}"
                        ):
                            result = api.update_user(user['id'], {"is_active": not user['is_active']})
                            if result:
                                st.success("User status updated!")
                                st.rerun()
                        
                        # Edit user
                        if st.button("Edit", key=f"edit_user_{user['id']}"):
                            st.session_state[f"edit_user_{user['id']}"] = True
                        
                        # Delete user
                        if st.button("Delete", key=f"delete_user_{user['id']}", type="secondary"):
                            if api.delete_user(user['id']):
                                st.success("User deleted!")
                                st.rerun()
                    
                    # Edit form (conditional)
                    if st.session_state.get(f"edit_user_{user['id']}", False):
                        with st.form(f"edit_user_form_{user['id']}"):
                            new_name = st.text_input("Name", value=user['name'])
                            new_email = st.text_input("Email", value=user['email'])
                            
                            col1, col2 = st.columns(2)
                            with col1:
                                if st.form_submit_button("Update User"):
                                    update_data = {
                                        "name": new_name,
                                        "email": new_email
                                    }
                                    result = api.update_user(user['id'], update_data)
                                    if result:
                                        st.success("User updated successfully!")
                                        st.session_state[f"edit_user_{user['id']}"] = False
                                        st.rerun()
                            
                            with col2:
                                if st.form_submit_button("Cancel"):
                                    st.session_state[f"edit_user_{user['id']}"] = False
                                    st.rerun()
        else:
            st.info("No users found. Create your first user!")
    
    with tab2:
        st.subheader("Create New User")
        
        with st.form("create_user_form"):
            name = st.text_input("Full Name*", placeholder="Enter user's full name")
            email = st.text_input("Email Address*", placeholder="user@example.com")
            
            if st.form_submit_button("Create User"):
                if name and email:
                    user_data = {
                        "name": name,
                        "email": email
                    }
                    
                    result = api.create_user(user_data)
                    if result:
                        st.success("✅ User created successfully!")
                        st.rerun()
                else:
                    st.error("Please enter both name and email")
    
    with tab3:
        st.subheader("User Statistics")
        
        stats = api.get_stats()
        if stats and 'users' in stats:
            user_stats = stats['users']
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Total Users", user_stats['total'])
                st.metric("Active Users", user_stats['active'])
            
            with col2:
                st.metric("Inactive Users", user_stats['inactive'])
                
                # Activity rate
                if user_stats['total'] > 0:
                    activity_rate = (user_stats['active'] / user_stats['total']) * 100
                    st.metric("Activity Rate", f"{activity_rate:.1f}%")
        else:
            st.info("No statistics available")