import sqlite3
import requests
import json
from datetime import datetime

# 1. Функция для получения задач из БД на определенную дату
def get_tasks_for_date(target_date):
    conn = sqlite3.connect('app.db')
    cursor = conn.cursor()
    
    # Ищем задачи, где due_date совпадает с переданной датой
    cursor.execute("SELECT title, description FROM tasks WHERE due_date = ?", (target_date,))
    tasks = cursor.fetchall()
    
    conn.close()
    return tasks

def get_workload_score(tasks, date_str):
    if not tasks:
        return "1 (Задач нет)"

    # tasks — это список кортежей [(title, desc), (title, desc)]
    # Делаем красивый список строк для ИИ
    tasks_list = []
    for t in tasks:
        title, desc = t
        tasks_list.append(f"Задача: {title}. Описание: {desc}")
    
    tasks_text = "\n".join(tasks_list)
    
    prompt = f"""
    Проанализируй список дел на {date_str}.
    Учти что по описанию надо смотреть насколько сложное дело.
    Задачи:
    {tasks_text}

    Оцени общую загруженность по шкале:
    1 - день свободен
    2 - нормальный рабочий день
    3 - завал, задач слишком много

    ОТВЕТ ДАЙ СТРОГО ТОЛЬКО ОДНОЙ ЦИФРОЙ 1, 2 или 3.
    Ответ:"""

    url = "http://localhost:11434/api/generate"
    data = {
        "model": "llama3", 
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(url, json=data)
        response.raise_for_status()
        # Извлекаем только саму цифру из ответа
        result = response.json().get('response', '').strip()
        return result
    except Exception as e:
        return f"Ошибка: {e}"


# 3. Основной запуск
if __name__ == '__main__':
    # Допустим, мы проверяем задачи на сегодня
    today = datetime.now().strftime("%Y-%m-%d") # Формат должен совпадать с тем, как вы храните в БД
    
    user_tasks = get_tasks_for_date(today)
    
    print(f"Найдено задач: {len(user_tasks)}")
    score = get_workload_score(user_tasks, today)
    
    print(f"Оценка загруженности от Ollama: {score}")
