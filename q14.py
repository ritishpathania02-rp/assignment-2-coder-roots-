employee_details = {
    101: {"name": "Alice", "department": "HR", "salary": 45000},
    102: {"name": "Bob", "department": "IT", "salary": 60000},
    103: {"name": "Charlie", "department": "Finance", "salary": 75000},
    104: {"name": "David", "department": "Marketing", "salary": 50000},
    105: {"name": "Eva", "department": "IT", "salary": 90000}
}


employee_names = [
    details["name"]
    for details in employee_details.values()
    if details["salary"] > 50000
]

print(employee_names)