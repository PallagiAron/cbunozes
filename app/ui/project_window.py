import datetime
import tkinter as tk
from tkinter import messagebox

import customtkinter as ctk
from tkcalendar import DateEntry


class ProjectWindow(ctk.CTkToplevel):
    def __init__(self, master, title, on_save, project=None):
        super().__init__(master)
        self.title(title)
        self.geometry('420x460')
        self.resizable(False, False)
        self.on_save = on_save
        self.project = project or {}

        self._build_ui()
        self._populate_fields()
        self.grab_set()
        self.focus()

    def _build_ui(self):
        self.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(self, text='Projekt neve', anchor='w').grid(row=0, column=0, sticky='ew', padx=20, pady=(20, 6))
        self.name_entry = ctk.CTkEntry(self)
        self.name_entry.grid(row=1, column=0, sticky='ew', padx=20)

        ctk.CTkLabel(self, text='Leírás', anchor='w').grid(row=2, column=0, sticky='ew', padx=20, pady=(16, 6))
        self.description_text = tk.Text(self, height=6, wrap='word')
        self.description_text.grid(row=3, column=0, sticky='ew', padx=20)

        ctk.CTkLabel(self, text='Kezdés dátuma', anchor='w').grid(row=4, column=0, sticky='ew', padx=20, pady=(16, 6))
        self.start_date_frame = tk.Frame(self)
        self.start_date_frame.grid(row=5, column=0, sticky='w', padx=20)
        self.start_entry = DateEntry(self.start_date_frame, date_pattern='yyyy-mm-dd', width=16)
        self.start_entry.pack(side='left')

        ctk.CTkLabel(self, text='Határidő', anchor='w').grid(row=6, column=0, sticky='ew', padx=20, pady=(16, 6))
        self.due_date_frame = tk.Frame(self)
        self.due_date_frame.grid(row=7, column=0, sticky='w', padx=20)
        self.due_entry = DateEntry(self.due_date_frame, date_pattern='yyyy-mm-dd', width=16)
        self.due_entry.pack(side='left')

        btn_frame = ctk.CTkFrame(self, fg_color='transparent')
        btn_frame.grid(row=8, column=0, sticky='ew', padx=20, pady=20)
        btn_frame.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkButton(btn_frame, text='Mentés', command=self._save).grid(row=0, column=0, sticky='ew', padx=(0, 6))
        ctk.CTkButton(btn_frame, text='Mégse', fg_color='#b0b0b0', hover_color='#999999', command=self.destroy).grid(row=0, column=1, sticky='ew', padx=(6, 0))

    def _populate_fields(self):
        self.name_entry.insert(0, self.project.get('name', ''))
        self.description_text.insert('1.0', self.project.get('description', '') or '')
        if self.project.get('start_date'):
            self.start_entry.set_date(self.project['start_date'])
        else:
            self.start_entry.delete(0, tk.END)
        if self.project.get('due_date'):
            self.due_entry.set_date(self.project['due_date'])
        else:
            self.due_entry.delete(0, tk.END)

    def _save(self):
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showwarning('Hiányzó adat', 'A projekt neve kötelező.')
            return

        description = self.description_text.get('1.0', tk.END).strip()
        try:
            start_date = self._validate_date(self.start_entry.get().strip())
            due_date = self._validate_date(self.due_entry.get().strip())
        except ValueError as exc:
            messagebox.showwarning('Érvénytelen dátum', str(exc))
            return

        self.on_save({
            'name': name,
            'description': description,
            'start_date': start_date,
            'due_date': due_date,
        })
        self.destroy()

    def _validate_date(self, value):
        print(f"Validating date: '{value}'")
        if not value:
            return None
        try:
            datetime.datetime.strptime(value, '%Y-%m-%d')
            return value
        except ValueError:
            raise ValueError('A dátum formátuma YYYY-MM-DD kell legyen.')
