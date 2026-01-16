import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = None
    st.session_state.token = None

# ...............login
if not st.session_state.logged_in:
    st.title(" Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Login"):
            res = requests.post(
                f"{API_URL}/login",
                json={"username": username, "password": password}
            )

            if res.status_code == 200:
                data = res.json()
                st.session_state.logged_in = True
                st.session_state.username = data["username"]
                st.session_state.token = data["token"]
                st.success("Login successful")
                st.rerun()
            else:
                st.error("Invalid username or password")
# ..........signup
    with col2:
        if st.button("Signup"):
            res = requests.post(
                f"{API_URL}/signup",
                json={"username": username, "password": password}
            )
            if res.status_code == 200:
                st.success("Signup successful! Please login.")
            else:
                st.error("User already exists")


# .....dashboard
else:
    st.title("Task Manager")
    st.write(f"Welcome, **{st.session_state.username}**")

    st.divider()

    # -------- createtask
    st.subheader("Create Task")
    with st.form("task_form"):
        title = st.text_input("Title")
        description = st.text_area("Description")
        due_date = st.date_input("Due Date")
        priority = st.selectbox("Priority", ["Low", "Medium", "High"])

        if st.form_submit_button("Add Task"):
            res = requests.post(
                f"{API_URL}/tasks",
                json={
                    "title": title,
                    "description": description,
                    "due_date": str(due_date),
                    "priority": priority
                }
            )
            if res.status_code == 200:
                st.success("Task added")
                # st.rerun()
            else:
                st.error("Failed to add task")

    st.divider()

    # -------- views
    st.subheader("Task List")
    if st.button("Get tasks"):
        res = requests.get(f"{API_URL}/tasks")
        tasks = res.json()

        if tasks:
            st.table(tasks)
        else:
            st.info("No tasks available")

    # ------------update using taskid
    st.divider()
    st.subheader("Update Task")
    with st.form("form"):
        task_id=st.number_input("enter taskid",step=1)
        title = st.text_input("Title")
        description = st.text_area("Description")
        due_date = st.date_input("Due Date")
        priority = st.selectbox("Priority", ["Low", "Medium", "High"])

        if st.form_submit_button("Update Task"):
            res = requests.put(
                f"{API_URL}/tasks/{task_id}",
                json={
                    "title": title,
                    "description": description,
                    "due_date": str(due_date),
                    "priority": priority
                }
            )
            if res.status_code == 200:
                st.success("Task updated")
                # st.rerun()
            else:
                st.error("Failed to update task")
        
            # --------------ask taskid to delete the task 
    st.divider()
    task_id=st.text_input("enter the task id")
    if st.button("delete"):
        res = requests.delete(f"{API_URL}/tasksdel/{task_id}")
        tasks = res.json()
        st.success("deleted")

    st.divider()
    # ====upload 
    file_upload=st.file_uploader("upload a file")
    if file_upload is not None:
        file={"file":(file_upload.name,file_upload,file_upload.type)}      
        response=requests.post(f"{API_URL}/uploadfile",files=file)      
        if response.status_code==200:
            st.success("file uploaded successfully")
        else:
            st.error("file upload failed")
        
    # -------logout
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = None
        st.session_state.token = None
        st.rerun()
