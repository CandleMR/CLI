import sqlite3
from datetime import datetime


def init_db():
    connect = sqlite3.connect("sentinel_logs.db")
    cur = connect.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS actions_log(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    instance_id INTEGER,
    action_taken TEXT,
    reason TEXT,
    cost_saved REAL)""")
    connect.commit()
    connect.close()


def log_action(instance_id, action_taken, reason, cost_saved):
    timestamp = str(datetime.now())
    connect = sqlite3.connect("sentinel_logs.db")
    cur = connect.cursor()
    cur.execute("""INSERT INTO actions_log (timestamp, instance_id, action_taken, reason, cost_saved) VALUES (?,?,?,?,?)""",(timestamp ,instance_id ,action_taken ,reason ,cost_saved))
    connect.commit()
    connect.close()


def get_report():
    connect = sqlite3.connect("sentinel_logs.db")
    cur = connect.cursor()
    cur.execute("SELECT * FROM actions_log")
    rows = cur.fetchall()
    connect.close()
    return rows
