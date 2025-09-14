from flask_sqlalchemy import SQLAlchemy
from enum import Enum as PyEnum

db = SQLAlchemy()

class UserType(PyEnum):
    CHILD = "CHILD"
    PARENT = "PARENT"

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    first_name = db.Column(db.String(255), nullable=False)
    last_name = db.Column(db.String(255), nullable=False)
    user_type = db.Column(db.Enum(UserType), nullable=False)
    
    def __repr__(self):
        return f'<User {self.first_name} {self.last_name}>'

class Parent(db.Model):
    __tablename__ = 'parents'
    
    id = db.Column(db.Integer, db.ForeignKey('users.id'), primary_key=True)
    street = db.Column(db.String(255), nullable=False)
    city = db.Column(db.String(255), nullable=False)
    state = db.Column(db.String(255), nullable=False)
    zip_code = db.Column(db.String(255), nullable=False)
    
    # Relationships
    user = db.relationship("User", foreign_keys=[id], backref="parent_info", uselist=False)
    children = db.relationship("Child", back_populates="parent", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f'<Parent {self.user.first_name} {self.user.last_name}>'

class Child(db.Model):
    __tablename__ = 'children'
    
    id = db.Column(db.Integer, db.ForeignKey('users.id'), primary_key=True)
    parent_id = db.Column(db.Integer, db.ForeignKey('parents.id'), nullable=False)
    
    # Relationships
    user = db.relationship("User", foreign_keys=[id], backref="child_info", uselist=False)
    parent = db.relationship("Parent", back_populates="children")
    
    def __repr__(self):
        return f'<Child {self.user.first_name} {self.user.last_name}>'
