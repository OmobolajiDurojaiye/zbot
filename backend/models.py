from . import db
from . import bcrypt

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    security_question = db.Column(db.String(255), nullable=False)
    security_answer_hash = db.Column(db.String(128), nullable=False)

    def set_password(self, password):
        self.password_hash = bcrypt.generate_password_hash(password).decode('utf8')

    def check_password(self, password):
        return bcrypt.check_password_hash(self.password_hash, password)

    def set_security_answer(self, answer):
        self.security_answer_hash = bcrypt.generate_password_hash(answer).decode('utf8')

    def check_security_answer(self, answer):
        return bcrypt.check_password_hash(self.security_answer_hash, answer)

    def __repr__(self):
        return f"User('{self.email}')"