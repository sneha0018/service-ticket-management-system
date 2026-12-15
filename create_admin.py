from app import create_app
from app.extensions import db
from app.models import User
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():

    email = "admin@datalogics.com"

    existing = User.query.filter_by(email=email).first()

    if existing:
        print("Admin already exists")

    else:
        admin = User(
            name="System Admin",
            email=email,
            password=generate_password_hash("Admin@123"),
            role="admin"
        )

        db.session.add(admin)
        db.session.commit()

        print("Admin account created successfully")