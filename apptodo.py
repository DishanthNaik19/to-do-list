# -*- coding: utf-8 -*-
"""
Created on Fri Aug 15 23:40:25 2025

@author: Dishanth
"""

import streamlit as st
from datetime import datetime

st.set_page_config(page_title="AI To-Do List", page_icon="✅", layout="centered")

st.title("📝 AI-Powered To-Do List")
st.write("Organize your tasks efficiently with AI suggestions!")

if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Task input
task = st.text_input("Add a new task:")
if st.button("Add Task"):
    if task:
        st.session_state.tasks.append({"task": task, "done": False, "created": datetime.now()})
        st.success(f"Task '{task}' added!")
    else:
        st.warning("Please enter a task.")

# Display tasks
st.subheader("Your Tasks")
for i, t in enumerate(st.session_state.tasks):
    col1, col2 = st.columns([0.8, 0.2])
    with col1:
        st.write(f"{'✅' if t['done'] else '⬜'} {t['task']}")
    with col2:
        if st.button("Mark Done", key=f"done_{i}"):
            st.session_state.tasks[i]["done"] = True

# AI suggestions
st.subheader("💡 AI Suggestions for Your Day")
if st.button("Get AI Suggestions"):
    suggestions = [
        "Break large tasks into smaller, actionable steps.",
        "Tackle the most important task first.",
        "Set a timer for focused work sessions.",
        "Review and adjust your list at the end of the day."
    ]
    for s in suggestions:
        st.info(s)
