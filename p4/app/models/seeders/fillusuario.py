import os
from database import db
from models import Usuario  # Import your models
from werkzeug.security import generate_password_hash

def seedUsuario():
    # Example seeding for Usuario model
    admin = Usuario(username='admin', 
                 email= "admin@example.com", 
                 password_hash= generate_password_hash(os.environ["SEED_PASSWORD"]), 
                 role= "admin", 
                 )
    user = Usuario(username='user', 
                 email= "user@example.com", 
                 password_hash= generate_password_hash(os.environ["SEED_PASSWORD"]), 
                 role= "user", 
                 )
    db.session.add(admin)
    db.session.add(user)
    db.session.commit()

    print("Users seeded.")

    return admin, user