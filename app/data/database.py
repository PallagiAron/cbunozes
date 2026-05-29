import configparser
from mysql.connector import connect, Error


class Database:
    def __init__(self, config_file='config.ini'):
        self.config = self._load_config(config_file)
        self.conn = None
        self.connect()

    def _load_config(self, config_file):
        parser = configparser.ConfigParser()
        parser.read(config_file)
        if 'mysql' not in parser:
            raise ValueError(f"Missing 'mysql' section in {config_file}")

        section = parser['mysql']
        return {
            'host': section.get('host', '127.0.0.1'),
            'port': section.getint('port', 3306),
            'user': section.get('user', 'root'),
            'password': section.get('password', ''),
            'database': section.get('database', 'project_tracker'),
            'charset': 'utf8mb4',
        }

    def connect(self):
        try:
            self.conn = connect(**self.config)
            self.conn.autocommit = True
        except Error as exc:
            raise RuntimeError(f"MySQL connection failed: {exc}") from exc

    def _cursor(self):
        return self.conn.cursor(dictionary=True)

    def query(self, sql, params=None):
        with self._cursor() as cursor:
            cursor.execute(sql, params or ())
            return cursor.fetchall()

    def execute(self, sql, params=None):
        with self._cursor() as cursor:
            cursor.execute(sql, params or ())
            self.conn.commit()
            return cursor.lastrowid

    def get_statuses(self):
        return self.query('SELECT id, name FROM statusok ORDER BY id')

    def get_projects(self):
        return self.query('SELECT id, name, description, start_date, due_date FROM projektek ORDER BY id')

    def get_tasks(self, project_id=None, status_id=None, search=None):
        sql = '''
            SELECT
                t.id,
                t.title,
                t.description,
                t.due_date,
                t.status_id,
                s.name AS status_name,
                t.project_id,
                p.name AS project_name
            FROM feladatok t
            JOIN statusok s ON t.status_id = s.id
            JOIN projektek p ON t.project_id = p.id
        '''
        conditions = []
        params = []
        if project_id:
            conditions.append('t.project_id = %s')
            params.append(project_id)
        if status_id:
            conditions.append('t.status_id = %s')
            params.append(status_id)
        if search:
            conditions.append('(t.title LIKE %s OR t.description LIKE %s)')
            like_value = f'%{search}%'
            params.extend([like_value, like_value])
        if conditions:
            sql += ' WHERE ' + ' AND '.join(conditions)
        sql += ' ORDER BY t.due_date IS NULL, t.due_date, t.id'
        return self.query(sql, params)

    def get_task_counts_by_status(self):
        return self.query(
            'SELECT s.name AS status_name, COUNT(*) AS total FROM feladatok t JOIN statusok s ON t.status_id = s.id GROUP BY s.name ORDER BY s.id'
        )

    def create_project(self, name, description, start_date, due_date):
        return self.execute(
            'INSERT INTO projektek (name, description, start_date, due_date) VALUES (%s, %s, %s, %s)',
            (name, description, start_date or None, due_date or None),
        )

    def update_project(self, project_id, name, description, start_date, due_date):
        self.execute(
            'UPDATE projektek SET name = %s, description = %s, start_date = %s, due_date = %s WHERE id = %s',
            (name, description, start_date or None, due_date or None, project_id),
        )

    def delete_project(self, project_id):
        self.execute('DELETE FROM projektek WHERE id = %s', (project_id,))

    def create_task(self, title, description, due_date, status_id, project_id):
        return self.execute(
            'INSERT INTO feladatok (title, description, due_date, status_id, project_id) VALUES (%s, %s, %s, %s, %s)',
            (title, description, due_date or None, status_id, project_id),
        )

    def update_task(self, task_id, title, description, due_date, status_id, project_id):
        self.execute(
            'UPDATE feladatok SET title = %s, description = %s, due_date = %s, status_id = %s, project_id = %s WHERE id = %s',
            (title, description, due_date or None, status_id, project_id, task_id),
        )

    def delete_task(self, task_id):
        self.execute('DELETE FROM feladatok WHERE id = %s', (task_id,))
