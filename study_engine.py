# study_engine.py - Core Python engine demonstrating all concepts
import pandas as pd
import plotly.express as px
from collections import deque
import os
from datetime import datetime

class StudyBuddy:
    def __init__(self):
        self.resources = []
        self.notes_file = "study_notes.txt"
        self.progress_data = []
        
    # ITERATOR: Browse resources one by one
    def resource_iterator(self):
        for resource in self.resources:
            yield resource
    
    # FILE-BASED STORAGE: Save notes to file
    def save_note(self, note_text):
        with open(self.notes_file, 'a') as f:
            f.write(f"{datetime.now()}: {note_text}\n")
    
    def read_notes(self):
        if os.path.exists(self.notes_file):
            with open(self.notes_file, 'r') as f:
                return f.read()
        return "No notes yet!"
    
    # PRIORITY QUEUE: Manage study tasks
    def add_task(self, task, priority=1):
        if not hasattr(self, 'task_queue'):
            self.task_queue = deque()
        self.task_queue.append((priority, task))
        # Sort by priority (lower number = higher priority)
        self.task_queue = deque(sorted(self.task_queue, key=lambda x: x[0]))
    
    def get_next_task(self):
        if hasattr(self, 'task_queue') and self.task_queue:
            return self.task_queue.popleft()[1]
        return "No tasks!"
    
    # URGENT TASK WITH REMINDER
    def add_urgent_task(self, task):
        # Urgent tasks get highest priority and reminder
        self.add_task(task, priority=1)
        return f"🚨 URGENT: '{task}' added with highest priority! Complete ASAP!"
    
    # PROGRESS TRACKING with Pandas/Plotly
    def add_progress(self, subject, hours):
        self.progress_data.append({'Subject': subject, 'Hours': hours, 'Date': datetime.now()})
    
    def visualize_progress(self):
        if not self.progress_data:
            return "Add some study data first!"
        
        df = pd.DataFrame(self.progress_data)
        fig = px.bar(df, x='Subject', y='Hours', title='Study Progress')
        fig.write_html('static/progress_chart.html')
        return "Progress chart generated!"
    
    # SEARCH/FILTER resources
    def search_resources(self, keyword):
        return [res for res in self.resources if keyword.lower() in res.lower()]

# Create a global instance
study_buddy = StudyBuddy()

# Demo data
study_buddy.resources = ["Python Basics", "Flask Tutorial", "Pandas Guide", "Plotly Examples"]
study_buddy.add_task("Complete Python project", priority=1)
study_buddy.add_task("Read documentation", priority=2)
