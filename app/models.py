from datetime import datetime
from . import db

class Estudiante(db.Model):
    __tablename__ = 'students'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    legajo = db.Column(db.String(20), unique=True, nullable=False)

    def __repr__(self):
        return f'<Estudiante {self.nombre}>'

class Materia(db.Model):
    __tablename__ = 'subjects'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    codigo = db.Column(db.String(20), unique=True, nullable=False)

    def __repr__(self):
        return f'<Materia {self.nombre}>'

class Inscripcion(db.Model):
    __tablename__ = 'enrollments'
    id = db.Column(db.Integer, primary_key=True)
    estudiante_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    materia_id = db.Column(db.Integer, db.ForeignKey('subjects.id'), nullable=False)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    estudiante = db.relationship('Estudiante', backref=db.backref('inscripciones', lazy=True))
    materia = db.relationship('Materia', backref=db.backref('inscripciones', lazy=True))

    def __repr__(self):
        return f'<Inscripcion Estudiante:{self.estudiante_id} Materia:{self.materia_id}>'
