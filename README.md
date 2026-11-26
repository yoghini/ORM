# Ex02 Django ORM Web Application
## Date: 27-11-2026

## AIM
To develop a Django Application to store and retrieve data from a Vehicle Service Database platform using Object Relational Mapping(ORM).

## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Detect changes and create migration files that describe how to modify the database schema

### STEP 5:
Execute the migration files and update the database schema to match your Django models

### STEP 6:
Create a superuser with full access rights to all models and data through the admin interface.

### STEP 7:
Apply the migration files of the created app to the database

### STEP 8:
Execute Django admin using localhost and create details for 10 entries

## PROGRAM
<!DOCTYPE html>
<html>
<head>
    <title>Food Orders</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 30px;
        }

        h1 {
            text-align: center;
            color: #333;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 25px;
        }

        th, td {
            border: 1px solid #cbd5e1;
            padding: 12px;
            text-align: center;
            font-size: 18px;
        }

        th {
            background-color: #ffffff;
        }

        tr:nth-child(even) {
            background-color: #f1f5f9;
        }

        tr:hover {
            background-color: #e2e8f0;
        }
    </style>
</head>

<body>

    <h1>Food Order Management</h1>

    <table>

        <tr>
            <th>S. No.</th>
            <th>Customer Name</th>
            <th>Food Item</th>
            <th>Quantity</th>
            <th>Price (₹)</th>
            <th>Is Delivered</th>
        </tr>

        {% for order in orders %}

        <tr>
            <td>{{ forloop.counter }}</td>
            <td>{{ order.customer_name }}</td>
            <td>{{ order.food_item }}</td>
            <td>{{ order.quantity }}</td>
            <td>{{ order.price }}</td>

            <td>
                {% if order.is_delivered %}
                    Yes
                {% else %}
                    No
                {% endif %}
            </td>
        </tr>

        {% endfor %}

    </table>

</body>
</html>



## OUTPUT
<img width="1908" height="1030" alt="image" src="https://github.com/user-attachments/assets/48fbf78b-2778-4803-a15b-63c0d7c4420c" />



## RESULT
Thus the program for creating vehicle service Database using ORM hss been executed successfully.
