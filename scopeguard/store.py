import sqlite3
from decimal import Decimal, InvalidOperation

def cents(value):
    try:
        d=Decimal(str(value))
        if not d.is_finite() or d<0 or d>100000000 or d!=d.quantize(Decimal('.01')):
            raise ValueError('Invalid amount')
        return int(d*100)
    except InvalidOperation as e:
        raise ValueError('Invalid amount') from e

class Store:
    def __init__(self,path):
        self.db=sqlite3.connect(path)
        self.db.row_factory=sqlite3.Row
        self.db.execute('PRAGMA foreign_keys=ON')
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS projects(id INTEGER PRIMARY KEY,name TEXT NOT NULL,base INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS changes(id INTEGER PRIMARY KEY,project INTEGER NOT NULL REFERENCES projects(id),description TEXT NOT NULL,hours TEXT NOT NULL,rate INTEGER NOT NULL,cost INTEGER NOT NULL,status TEXT NOT NULL DEFAULT 'pending');
        """)
    def project(self,name,base):
        if not name.strip():
            raise ValueError('Name required')
        with self.db:
            return self.db.execute('INSERT INTO projects(name,base) VALUES(?,?)',(name,cents(base))).lastrowid
    def change(self,project,description,hours,rate):
        h=cents(hours)
        r=cents(rate)
        if not description.strip() or not h:
            raise ValueError('Description and positive hours required')
        cost=(h*r+50)//100
        with self.db:
            return self.db.execute('INSERT INTO changes(project,description,hours,rate,cost) VALUES(?,?,?,?,?)',(project,description,str(Decimal(h)/100),r,cost)).lastrowid
    def decide(self,key,status):
        if status not in ('approved','declined'):
            raise ValueError('Invalid decision')
        with self.db:
            if not self.db.execute("UPDATE changes SET status=? WHERE id=? AND status='pending'",(status,key)).rowcount:
                raise ValueError('No pending request')
    def report(self,key):
        row=self.db.execute('SELECT * FROM projects WHERE id=?',(key,)).fetchone()
        if row is None:
            raise ValueError('Unknown project')
        changes=[dict(x) for x in self.db.execute('SELECT * FROM changes WHERE project=? ORDER BY id',(key,))]
        return {'project':dict(row),'changes':changes,'approved_total_cents':row['base']+sum(x['cost'] for x in changes if x['status']=='approved')}
