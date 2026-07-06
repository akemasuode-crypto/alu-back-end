#!/usr/bin/python3
"""
Script that exports an employee's TODO list progress to CSV format.
"""
import csv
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
