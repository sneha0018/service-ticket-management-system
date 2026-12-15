# Service Ticket Management System

This is a Python Flask project developed to manage customer support tickets through REST APIs.

Customers can register, log in, create support tickets and check their ticket status. Administrators can view all tickets, update ticket details and delete tickets when required.

## Technologies Used

- Python
- Flask
- SQLite
- Flask-SQLAlchemy
- Flask-JWT-Extended
- Werkzeug
- python-dotenv
- Postman
- Git and GitHub

## Features

- Customer registration and login
- Password hashing for secure password storage
- JWT-based authentication
- Two user roles: Admin and Customer
- Customers can create and view their own tickets
- Administrators can view all customer tickets
- Administrators can view individual tickets
- Administrators can update ticket subject, description, priority and status
- Administrators can delete tickets
- Input validation for ticket priority and status
- Duplicate email checking
- Protected APIs with role-based access control
- Error handling and appropriate HTTP response codes

## Project Structure

```text
service-ticket-management/
│
├── app/
│   ├── __init__.py
│   ├── extensions.py
│   ├── models.py
│   ├── auth.py
│   ├── tickets.py
│   └── decorators.py
│
├── instance/
├── tests/
│   └── test_api.py
│
├── .env.example
├── .gitignore
├── config.py
├── create_admin.py
├── requirements.txt
├── run.py
├── schema.sql
└── README.md
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/sneha0018/service-ticket-management-system.git
cd service-ticket-management
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install the required packages

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the main project folder.

Add the following variables:

```env
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret
DATABASE_URL=sqlite:///tickets.db
ADMIN_EMAIL=admin@example.com
ADMIN_PASSWORD=your-strong-admin-password
```

Replace the sample values with your own secure values.

**Important:** Do not upload your actual `.env` file or secret keys to GitHub. The `.env.example` file is provided as a template.

### 6. Create the admin account

After configuring the environment variables, run:

```bash
python create_admin.py
```

This creates an administrator account using the email and password configured in the `.env` file, if the account does not already exist.

### 7. Run the application

```bash
python run.py
```

The application will start at:

```text
http://127.0.0.1:5000
```

## API Endpoints

### Authentication APIs

| Method | Endpoint         | Description                       |
| ------ | ---------------- | --------------------------------- |
| POST   | `/auth/register` | Register a new customer           |
| POST   | `/auth/login`    | Login and receive an access token |
| GET    | `/auth/profile`  | Get the logged-in user's profile  |

### Ticket APIs

| Method | Endpoint        | Description                        |
| ------ | --------------- | ---------------------------------- |
| POST   | `/tickets`      | Create a new ticket                |
| GET    | `/tickets`      | View tickets based on user role    |
| GET    | `/tickets/<id>` | View a particular ticket           |
| PUT    | `/tickets/<id>` | Update ticket details (Admin only) |
| DELETE | `/tickets/<id>` | Delete a ticket (Admin only)       |

### Authentication

For protected APIs, include the JWT access token in the Authorization header:

```text
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## Ticket Details

Each ticket contains:

- Ticket ID
- Customer name
- Customer email
- Subject
- Description
- Priority
- Status
- Created date

Available priorities:

- Low
- Medium
- High

Available statuses:

- Open
- In Progress
- Closed

## User Roles

### Customer

- Can register and log in.
- Can create support tickets.
- Can view their own tickets.
- Cannot update or delete tickets.

### Admin

- Can view all customer tickets.
- Can view individual tickets.
- Can update ticket subject and description.
- Can update ticket priority and status.
- Can delete tickets.

## Database

SQLite is used to store user and ticket information.

The project contains two main tables:

- **users:** Stores customer and administrator details, including hashed passwords and user roles.
- **tickets:** Stores support ticket details and the associated customer ID.

The database tables are created using SQLAlchemy ORM. The SQL table definitions are also provided in `schema.sql`.

## Testing

The APIs were tested using Postman. A total of 19 test scenarios were covered.

The following operations were tested:

- Customer registration and login
- JWT token generation and authentication
- Customer profile access
- Ticket creation and retrieval
- Admin access to all tickets
- Admin access to individual tickets
- Ticket subject, description, priority and status updates
- Ticket deletion
- Customer update and delete restrictions
- Duplicate email registration
- Invalid priority and status values
- Requests without an authentication token
- Login with invalid credentials

Postman screenshots of the API testing results are included in the assignment submission folder.

## What I Learned

While developing this project, I gained practical experience in building Flask REST APIs, implementing JWT authentication, password hashing, SQLAlchemy ORM and role-based access control.

I also learned how to test APIs using Postman, validate user inputs and handle different HTTP response codes.

## Author

Developed as part of a Python Backend Developer technical assignment.
