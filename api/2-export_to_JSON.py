#!/usr/bin/python3
"""
Script that exports an employee's TODO list progress to JSON format.
"""
import json
import requests
import sys


if __name__ == "__main__":
    employee_id = sys.argv[1]
    base_url = "https://jsonplaceholder.typicode.com"

    # Get employee info
    user_response = requests.get("{}/users/{}".format(base_url, employee_id))
    user_data = user_response.json()
    username = user_data.get("username")

    # Get all todos for this employee
    todos_response = requests.get(
        "{}/todos".format(base_url),
        params={"userId": employee_id}
    )
    todos_data = todos_response.json()

    tasks_list = []
    for task in todos_data:
        tasks_list.append({
            "task": task.get("title"),
            "completed": task.get("completed"),
            "username": username
        })

    json_data = {employee_id: tasks_list}

    json_filename = "{}.json".format(employee_id)
    with open(json_filename, "w") as jsonfile:
        json.dump(json_data, jsonfile)
