#!/usr/bin/python3
"""
Script that exports an employee's TODO list progress to JSON format.
"""
import json
import sys
import urllib.request


if __name__ == "__main__":
    employee_id = sys.argv[1]
    base_url = "https://jsonplaceholder.typicode.com"

    with urllib.request.urlopen(
            "{}/users/{}".format(base_url, employee_id)) as response:
        user_data = json.loads(response.read().decode())
    username = user_data.get("username")

    with urllib.request.urlopen(
            "{}/todos?userId={}".format(base_url, employee_id)) as response:
        todos_data = json.loads(response.read().decode())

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
