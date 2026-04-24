from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DATABASE = 'app.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/tasks', methods=['GET'])
def get_tasks():
    conn = get_db_connection()
    tasks = conn.execute('SELECT * FROM tasks').fetchall()
    conn.close()
    return jsonify([dict(task) for task in tasks])

@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.json
    try:
        conn = get_db_connection()
        conn.execute(
            'INSERT INTO tasks (title, description, due_date, status, grup) VALUES (?, ?, ?, ?, ?)',
            (data['title'], data.get('description', ''), data.get('due_date'), 
             data.get('status', 'pending'), data.get('grup', 1))
        )
        conn.commit()
        conn.close()
        return jsonify({'status': 'success', 'message': 'Task added'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400


# Удалить задачу
@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    conn.commit()
    conn.close()
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
