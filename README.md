
# Ex 03 - CRUD Web Application Development Using Django

## AIM
To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## DESIGN STEPS

1. Create a Django project named `studentproject` and an application named `students`.
2. Define the Student model with Name and Email fields.
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the home() view to retrieve and display all student records.
6. Create the add operation to insert a new student record.
7. Create the update() view to modify an existing student record using its ID.
8. Create the delete() view to remove a student record using its ID.
9. Design HTML pages with forms and buttons for CRUD operations.
10. Run the Django development server and test all CRUD operations.

## PROGRAM

### 1. Student Model
File: `students/models.py`

Defines the Student model with Name and Email fields.

### 2. Views
File: `students/views.py`

Implements the Home, Create, Update, and Delete operations.

### 3. URL Configuration
Files: `students/urls.py` and `studentproject/urls.py`

Connects the application views to their respective URLs.

### 4. HTML Templates
- `students/templates/students/home.html`
- `students/templates/students/update.html`

Provides the user interface for managing student records.

## EXECUTION

Run the following commands:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Open the application in a browser:

`http://127.0.0.1:8000/`

## OUTPUT

### Create and Read
![Create and Read](output/output1.png)

### Update
![Update](output/output2.png)

### Delete
![Delete](output/output3.png)

## RESULT

A Django-based CRUD web application was successfully developed using HTML and SQLite. All four operations — Create, Read, Update, and Delete — were implemented and tested successfully.
