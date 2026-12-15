# Service Ticket Management System

This is a Python Flask project that I developed to manage customer support tickets through REST APIs.

Customers can register, log in, create support tickets and check their ticket status. Admins can view all tickets, update ticket details and delete tickets when required.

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
- JWT authentication
- Two user roles: Admin and Customer
- Customers can create and view their own tickets
- Admins can view all customer tickets
- Admins can update ticket status and priority
- Admins can delete tickets
- Input validation for ticket priority and status
- Duplicate email checking
- Protected APIs based on user roles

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
├── .env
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
git clone YOUR_GITHUB_REPOSITORY_URL
cd service-ticket-management
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install the required packages

```bash
pip install -r requirements.txt
```

### 5. Set up environment variables

Create a `.env` file in the main project folder and add:

```env
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret
DATABASE_URL=sqlite:///tickets.db
```

Replace the sample values with your own secret keys. Do not upload the `.env` file to GitHub.

### 6. Create the admin account

```bash
python create_admin.py
```

This creates the admin account if it does not already exist.

### 7. Run the application

```bash
python run.py
```

The application will start at:

`http://127.0.0.1:5000`

## API Endpoints

### Authentication APIs

| Method | Endpoint         | Description                      |
| ------ | ---------------- | -------------------------------- |
| POST   | `/auth/register` | Register a customer              |
| POST   | `/auth/login`    | Login and get an access token    |
| GET    | `/auth/profile`  | Get the logged-in user's details |

### Ticket APIs

| Method | Endpoint        | Description                                   |
| ------ | --------------- | --------------------------------------------- |
| POST   | `/tickets`      | Create a new ticket                           |
| GET    | `/tickets`      | View tickets                                  |
| GET    | `/tickets/<id>` | View a particular ticket                      |
| PUT    | `/tickets/<id>` | Update ticket status or priority (Admin only) |
| DELETE | `/tickets/<id>` | Delete a ticket (Admin only)                  |

For protected APIs, pass the access token in the Authorization header:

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

Available priorities: `Low`, `Medium`, `High`

Available statuses: `Open`, `In Progress`, `Closed`

## User Roles

### Customer

- Can register and log in.
- Can create support tickets.
- Can view their own tickets.
- Cannot update or delete tickets.

### Admin

- Can view all customer tickets.
- Can view individual tickets.
- Can update ticket priority and status.
- Can delete tickets.

## Database

I used SQLite to store user and ticket information.

The project has two main tables:

- `users` – stores customer and admin details, including hashed passwords and roles.
- `tickets` – stores support ticket details and the related customer ID.

The database tables are created using SQLAlchemy. The SQL table definitions are also available in `schema.sql`.

## Testing

I tested the APIs using Postman. All 19 test cases were completed successfully.

The following operations were tested:

- Customer registration and login
- JWT token generation and authentication
- Customer profile access
- Ticket creation and retrieval
- Admin access to all tickets
- Ticket status and priority updates
- Ticket deletion
- Customer access restrictions
- Duplicate email registration
- Invalid priority and status values
- Requests without an authentication token
- Login with invalid credentials

## What I Learned

While building this project, I worked with Flask REST APIs, JWT authentication, password hashing, SQLAlchemy ORM and role-based access control. I also learned how to test APIs using Postman and handle different HTTP response codes.

## Author

Developed by me as part of a Python Backend Developer technical assignment.
