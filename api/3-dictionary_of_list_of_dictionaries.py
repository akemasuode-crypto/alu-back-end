#!/usr/bin/python3
"""
Script that exports all employees' TODO list progress to JSON format.
"""
import json
import requests


if __name__ == "__main__":
    base_url = "https://jsonplaceholder.typicode.com"

    # Get all users
    users_response = requests.get("{}/users".format(base_url))
    users_data = users_response.json()

    # Get all todos
    todos_response = requests.get("{}/todos".format(base_url))
    todos_data = todos_response.json()

    all_employees_data = {}

    for user in users_data:
        user_id = user.get("id")
        username = user.get("username")

        user_tasks = []
        for task in todos_data:
            if task.get("userId") == user_id:
                user_tasks.append({
                    "username": username,
                    "task": task.get("title"),
                    "completed": task.get("completed")
                })

        all_employees_data[str(user_id)] = user_tasks

    with open("todo_all_employees.json", "w") as jsonfile:
        json.dump(all_employees_data, jsonfile)
