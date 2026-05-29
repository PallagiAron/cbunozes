import datetime
import tkinter as tk
from tkinter import messagebox, ttk

import customtkinter as ctk
from tkcalendar import DateEntry

from app.data.database import Database
from app.ui.project_window import ProjectWindow
from app.ui.task_window import TaskWindow


class ProjectTrackerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title('Projekt Feladatkövető')
        self.geometry('1180x760')
        self.minsize(1080, 720)

        self.db = Database()
        self.status_list = []
        self.project_list = []
        self.task_list = []
        self.selected_task_id = None
        self.selected_project_id = None

        ctk.set_appearance_mode('System')
        ctk.set_default_color_theme('blue')

        self._build_ui()
        self._load_references()
        self._load_projects()
        self._load_tasks()
        self._refresh_report()

    def _build_ui(self):
        self.grid_columnconfigure((0, 1, 2), weight=1, uniform='col')
        self.grid_rowconfigure(0, weight=1)

        self.left_panel = ctk.CTkFrame(self, fg_color='#f0f0f0')
        self.left_panel.grid(row=0, column=0, sticky='nsew', padx=10, pady=10)
        self.middle_panel = ctk.CTkFrame(self, fg_color='#ffffff')
        self.middle_panel.grid(row=0, column=1, sticky='nsew', padx=10, pady=10)
        self.right_panel = ctk.CTkFrame(self, fg_color='#f7f7f7')
        self.right_panel.grid(row=0, column=2, sticky='nsew', padx=10, pady=10)

        self._build_project_area()
        self._build_task_area()
        self.task_editor_frame = None
        self._build_report_area()

    def _build_project_area(self):
        header = ctk.CTkLabel(self.left_panel, text='Projektek', font=ctk.CTkFont(size=18, weight='bold'))
        header.pack(pady=(10, 10))

        self.project_listbox = tk.Listbox(self.left_panel, activestyle='none', exportselection=False)
        self.project_listbox.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        self.project_listbox.bind('<<ListboxSelect>>', self._on_project_selected)

        btn_frame = ctk.CTkFrame(self.left_panel, fg_color='transparent')
        btn_frame.pack(fill='x', padx=10, pady=(0, 10))

        ctk.CTkButton(btn_frame, text='Új projekt', command=self._add_project).pack(side='left', expand=True, padx=4)
        ctk.CTkButton(btn_frame, text='Szerkeszt', command=self._edit_project).pack(side='left', expand=True, padx=4)
        ctk.CTkButton(btn_frame, text='Törlés', command=self._delete_project).pack(side='left', expand=True, padx=4)

    def _build_task_area(self):
        control_frame = ctk.CTkFrame(self.middle_panel, fg_color='transparent')
        control_frame.pack(fill='x', pady=(10, 6), padx=10)

        self.project_filter = ctk.CTkOptionMenu(control_frame, values=['Minden projekt'], command=self._on_filter_changed)
        self.status_filter = ctk.CTkOptionMenu(control_frame, values=['Minden állapot'], command=self._on_filter_changed)
        self.search_entry = ctk.CTkEntry(control_frame, placeholder_text='Keresés feladat címben vagy leírásban...')
        self.search_entry.bind('<Return>', lambda event: self._load_tasks())

        self.project_filter.pack(side='left', padx=(0, 6), fill='x', expand=True)
        self.status_filter.pack(side='left', padx=(0, 6), fill='x', expand=True)
        self.search_entry.pack(side='left', padx=(0, 6), fill='x', expand=True)

        self.task_tree = ttk.Treeview(self.middle_panel, columns=('title', 'project', 'status', 'due'), show='headings', selectmode='browse')
        self.task_tree.heading('title', text='Feladat')
        self.task_tree.heading('project', text='Projekt')
        self.task_tree.heading('status', text='Státusz')
        self.task_tree.heading('due', text='Határidő')
        self.task_tree.column('title', width=220, anchor='w')
        self.task_tree.column('project', width=160, anchor='w')
        self.task_tree.column('status', width=120, anchor='w')
        self.task_tree.column('due', width=100, anchor='center')
        self.task_tree.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        self.task_tree.bind('<<TreeviewSelect>>', self._on_task_selected)

    def _build_task_editor(self):
        self.task_editor_frame = ctk.CTkFrame(self.right_panel, fg_color='transparent')
        self.task_editor_frame.pack(fill='both', expand=True)
        self.task_editor_frame.pack_forget()  # Kezdetben rejtve

    def _show_task_editor(self):
        if self.task_editor_frame:
            for widget in self.task_editor_frame.winfo_children():
                widget.destroy()
            self.task_editor_frame.pack(fill='both', expand=True)
            header = ctk.CTkLabel(self.task_editor_frame, text='Feladat szerkesztése', font=ctk.CTkFont(size=18, weight='bold'))
            header.pack(pady=(10, 12))
            self.title_entry = ctk.CTkEntry(self.task_editor_frame, placeholder_text='Cím')
            self.title_entry.pack(fill='x', padx=10, pady=(0, 10))
            self.description_text = tk.Text(self.task_editor_frame, height=8, wrap='word')
            self.description_text.pack(fill='both', padx=10, pady=(0, 10), expand=False)
            self.due_date_frame = tk.Frame(self.task_editor_frame)
            self.due_date_frame.pack(fill='x', padx=10, pady=(0, 10))
            self.due_entry = DateEntry(self.due_date_frame, date_pattern='yyyy-mm-dd', width=16)
            self.due_entry.pack(side='left')
            self.status_option = ctk.CTkOptionMenu(self.task_editor_frame, values=['Válassz státuszt'])
            self.project_option = ctk.CTkOptionMenu(self.task_editor_frame, values=['Válassz projektet'])
            self.status_option.pack(fill='x', padx=10, pady=(0, 10))
            self.project_option.pack(fill='x', padx=10, pady=(0, 10))
            btn_frame = ctk.CTkFrame(self.task_editor_frame, fg_color='transparent')
            btn_frame.pack(fill='x', padx=10)
            ctk.CTkButton(btn_frame, text='Mentés', command=self._save_task).pack(side='left', expand=True, padx=4)
            ctk.CTkButton(btn_frame, text='Törlés', fg_color='#d45252', hover_color='#b03030', command=self._delete_task).pack(side='left', expand=True, padx=4)

    def _hide_task_editor(self):
        if self.task_editor_frame:
            self.task_editor_frame.pack_forget()

    def _open_new_task_window(self):
        def on_save(task_data):
            title = task_data['title']
            description = task_data['description']
            due_date = task_data['due_date']
            status_id = self._selected_filter_id(task_data['status'], self.status_list)
            project_id = self._selected_filter_id(task_data['project'], self.project_list)
            if not status_id or not project_id:
                messagebox.showwarning('Hiányzó adat', 'Státusz és projekt kiválasztása kötelező.')
                return
            try:
                self.db.create_task(title, description, due_date, status_id, project_id)
                messagebox.showinfo('Siker', 'Új feladat létrehozva.')  
                self._load_tasks()
            except Exception as exc:
                messagebox.showerror('Hiba', str(exc))

        TaskWindow(self, 'Új feladat', on_save,
                   status_list=[s['name'] for s in self.status_list],
                   project_list=[p['name'] for p in self.project_list])


    def _build_report_area(self):
        report_frame = ctk.CTkFrame(self.right_panel, fg_color='#e9f1ff')
        report_frame.pack(fill='x', padx=10, pady=(20, 10))
        label = ctk.CTkLabel(report_frame, text='Egyszerű riport', font=ctk.CTkFont(size=16, weight='bold'))
        label.pack(pady=(10, 6))
        self.report_text = ctk.CTkLabel(report_frame, text='', justify='left')
        self.report_text.pack(padx=10, pady=(0, 10), anchor='w')

    def _load_references(self):
        self.status_list = self.db.get_statuses()
        self.project_list = self.db.get_projects()

        status_names = ['Minden állapot'] + [status['name'] for status in self.status_list]
        project_names = ['Minden projekt'] + [project['name'] for project in self.project_list]

        self.status_filter.configure(values=status_names)
        self.project_filter.configure(values=project_names)
        self.status_filter.set(status_names[0])
        self.project_filter.set(project_names[0])

        self.status_option.configure(values=['Válassz státuszt'] + [status['name'] for status in self.status_list])
        self.project_option.configure(values=['Válassz projektet'] + [project['name'] for project in self.project_list])

    def _load_projects(self):
        self.project_list = self.db.get_projects()
        self.project_listbox.delete(0, tk.END)
        for project in self.project_list:
            label = f"{project['id']} - {project['name']}"
            self.project_listbox.insert(tk.END, label)

    def _load_tasks(self):
        project_id = self._selected_filter_id(self.project_filter.get(), self.project_list)
        status_id = self._selected_filter_id(self.status_filter.get(), self.status_list)
        search_text = self.search_entry.get().strip() or None

        tasks = self.db.get_tasks(project_id=project_id, status_id=status_id, search=search_text)
        self.task_tree.delete(*self.task_tree.get_children())
        self.task_list = tasks
        for task in tasks:
            due_text = task['due_date'].strftime('%Y-%m-%d') if task['due_date'] else ''
            self.task_tree.insert('', tk.END, iid=task['id'], values=(task['title'], task['project_name'], task['status_name'], due_text))

        self._refresh_report()

    def _selected_filter_id(self, value, reference_list):
        if value is None or value.startswith('Minden') or value.startswith('Válassz'):
            return None
        for item in reference_list:
            if item['name'] == value:
                return item['id']
        return None

    def _on_filter_changed(self, _=None):
        self._load_tasks()

    def _on_project_selected(self, event=None):
        selection = self.project_listbox.curselection()
        if not selection:
            self.selected_project_id = None
            return
        index = selection[0]
        self.selected_project_id = self.project_list[index]['id']

    def _on_task_selected(self, event=None):
        selected = self.task_tree.selection()
        if not selected:
            self.selected_task_id = None
            self._hide_task_editor()
            return
        task_id = int(selected[0])
        task = next((item for item in self.task_list if item['id'] == task_id), None)
        if not task:
            self._hide_task_editor()
            return
        self.selected_task_id = task['id']
        self._show_task_editor()
        self.title_entry.delete(0, tk.END)
        self.title_entry.insert(0, task['title'])
        self.description_text.delete('1.0', tk.END)
        self.description_text.insert('1.0', task['description'] or '')
        if task['due_date']:
            self.due_entry.set_date(task['due_date'])
        else:
            self.due_entry.delete(0, tk.END)
        self.status_option.set(task['status_name'])
        self.project_option.set(task['project_name'])

    def _clear_task_form(self):
        self.selected_task_id = None
        if hasattr(self, 'title_entry'):
            self.title_entry.delete(0, tk.END)
        if hasattr(self, 'description_text'):
            self.description_text.delete('1.0', tk.END)
        if hasattr(self, 'due_entry'):
            self.due_entry.delete(0, tk.END)
        if hasattr(self, 'status_option'):
            self.status_option.set('Válassz státuszt')
        if hasattr(self, 'project_option'):
            self.project_option.set('Válassz projektet')
        self._hide_task_editor()


    def _validate_date(self, value):
        if not value:
            return None
        try:
            datetime.datetime.strptime(value, '%Y-%m-%d')
            return value
        except ValueError:
            raise ValueError('A határidő formátuma YYYY-MM-DD kell legyen.')

    def _save_task(self):
        title = self.title_entry.get().strip()
        if not title:
            messagebox.showwarning('Hiányzó adat', 'A feladat cím megadása kötelező.')
            return
        description = self.description_text.get('1.0', tk.END).strip()
        due_date = self._validate_date(self.due_entry.get().strip())
        status_id = self._selected_filter_id(self.status_option.get(), self.status_list)
        project_id = self._selected_filter_id(self.project_option.get(), self.project_list)

        if not status_id or not project_id:
            messagebox.showwarning('Hiányzó adat', 'Státusz és projekt kiválasztása kötelező.')
            return

        try:
            if self.selected_task_id:
                self.db.update_task(self.selected_task_id, title, description, due_date, status_id, project_id)
                messagebox.showinfo('Siker', 'A feladat frissítve lett.')
            else:
                self.db.create_task(title, description, due_date, status_id, project_id)
                messagebox.showinfo('Siker', 'Új feladat létrehozva.')
            self._clear_task_form()
            self._load_tasks()
        except Exception as exc:
            messagebox.showerror('Hiba', str(exc))

    def _delete_task(self):
        if not self.selected_task_id:
            messagebox.showwarning('Nincs feladat kiválasztva', 'Előbb válassz ki egy feladatot a listából.')
            return
        if messagebox.askyesno('Megerősítés', 'Biztosan törölni szeretnéd a kiválasztott feladatot?'):
            self.db.delete_task(self.selected_task_id)
            self.selected_task_id = None
            self._clear_task_form()
            self._load_tasks()

    def _add_project(self):
        def save_project(data):
            try:
                self.db.create_project(data['name'], data['description'], data['start_date'], data['due_date'])
                self._load_references()
                self._load_projects()
                self._load_tasks()
            except Exception as exc:
                messagebox.showerror('Hiba', str(exc))

        ProjectWindow(self, 'Új projekt', save_project)

    def _edit_project(self):
        if self.selected_project_id is None:
            messagebox.showwarning('Nincs projekt kiválasztva', 'Előbb válassz ki egy projektet a bal oldali listából.')
            return
        project = next((item for item in self.project_list if item['id'] == self.selected_project_id), None)
        if not project:
            return

        def save_project(data):
            try:
                self.db.update_project(self.selected_project_id, data['name'], data['description'], data['start_date'], data['due_date'])
                self._load_references()
                self._load_projects()
                self._load_tasks()
            except Exception as exc:
                messagebox.showerror('Hiba', str(exc))

        ProjectWindow(self, 'Projekt szerkesztése', save_project, project=project)

    def _delete_project(self):
        if self.selected_project_id is None:
            messagebox.showwarning('Nincs projekt kiválasztva', 'Előbb válassz ki egy projektet a bal oldali listából.')
            return
        if messagebox.askyesno('Megerősítés', 'Ez a projekthez kapcsolódó feladatokat is törölheti. Folytatod?'):
            self.db.delete_project(self.selected_project_id)
            self.selected_project_id = None
            self._load_references()
            self._load_projects()
            self._load_tasks()

    def _refresh_report(self):
        counts = self.db.get_task_counts_by_status()
        if not counts:
            self.report_text.configure(text='Nincs feladat jelenleg.')
            return
        summary = '\n'.join(f"{row['status_name']}: {row['total']}" for row in counts)
        self.report_text.configure(text=summary)
