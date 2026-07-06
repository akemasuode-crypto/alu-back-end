#!/usr/bin/python3
"""
Script that exports an employee's TODO list progress to CSV format.
"""
import csv
import sys
import urllib.request
import json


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

    csv_filename = "{}.csv".format(employee_id)

    with open(csv_filename, "w", newline="") as csvfile:
        writer = csv.writer(csvfile, quoting=csv.QUOTE_ALL)
        for task in todos_data:
            writer.writerow([
                employee_id,
                username,
                task.get("completed"),
                task.get("title")
            ])
