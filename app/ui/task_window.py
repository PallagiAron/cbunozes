import tkinter as tk
import customtkinter as ctk
from tkcalendar import DateEntry

class TaskWindow(ctk.CTkToplevel):
    def __init__(self, master, title, on_save, status_list, project_list):
        super().__init__(master)
        self.title(title)
        self.geometry('400x420')
        self.resizable(False, False)
        self.on_save = on_save
        self._build_ui(status_list, project_list)
        self.grab_set()
        self.focus()

    def _build_ui(self, status_list, project_list):
        self.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(self, text='Cím', anchor='w').grid(row=0, column=0, sticky='ew', padx=20, pady=(20, 6))
        self.title_entry = ctk.CTkEntry(self)
        self.title_entry.grid(row=1, column=0, sticky='ew', padx=20)

        ctk.CTkLabel(self, text='Leírás', anchor='w').grid(row=2, column=0, sticky='ew', padx=20, pady=(16, 6))
        self.description_text = tk.Text(self, height=5, wrap='word')
        self.description_text.grid(row=3, column=0, sticky='ew', padx=20)

        ctk.CTkLabel(self, text='Határidő', anchor='w').grid(row=4, column=0, sticky='ew', padx=20, pady=(16, 6))
        self.due_date_frame = tk.Frame(self)
        self.due_date_frame.grid(row=5, column=0, sticky='w', padx=20)
        self.due_entry = DateEntry(self.due_date_frame, date_pattern='yyyy-mm-dd', width=16)
        self.due_entry.pack(side='left')

        ctk.CTkLabel(self, text='Státusz', anchor='w').grid(row=6, column=0, sticky='ew', padx=20, pady=(16, 6))
        self.status_option = ctk.CTkOptionMenu(self, values=status_list)
        self.status_option.grid(row=7, column=0, sticky='ew', padx=20)

        ctk.CTkLabel(self, text='Projekt', anchor='w').grid(row=8, column=0, sticky='ew', padx=20, pady=(16, 6))
        self.project_option = ctk.CTkOptionMenu(self, values=project_list)
        self.project_option.grid(row=9, column=0, sticky='ew', padx=20)

        btn_frame = ctk.CTkFrame(self, fg_color='transparent')
        btn_frame.grid(row=12, column=0, sticky='ew', padx=20, pady=20)
        btn_frame.grid_columnconfigure(0, weight=1)
        ctk.CTkButton(btn_frame, text='Mentés', command=self._save).grid(row=0, column=0, sticky='ew')
        ctk.CTkButton(btn_frame, text='Mégse', fg_color='#b0b0b0', hover_color='#999999', command=self.destroy).grid(row=0, column=1, sticky='ew', padx=(6, 0))

    def _save(self):
        title = self.title_entry.get().strip()
        if not title:
            tk.messagebox.showwarning('Hiányzó adat', 'A feladat címe kötelező.')
            return
        description = self.description_text.get('1.0', tk.END).strip()
        due_date = self.due_entry.get().strip()
        status = self.status_option.get()
        project = self.project_option.get()
        self.on_save({
            'title': title,
            'description': description,
            'due_date': due_date,
            'status': status,
            'project': project,
        })
        self.destroy()