import tkinter as tk
from tkinter import messagebox

from app.ui.project_tracker_app import ProjectTrackerApp


if __name__ == '__main__':
    try:
        app = ProjectTrackerApp()
        app.mainloop()
    except Exception as exc:
        tk.messagebox.showerror('Hiba', str(exc))
