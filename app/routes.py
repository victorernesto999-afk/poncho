from flask import Blueprint, render_template, request, redirect, url_for
from . import db
from .models import Estudiante, Materia, Inscripcion

main = Blueprint('main', __name__)

@main.route('/')
def index():
    estudiantes = Estudiante.query.all()
    materias = Materia.query.all()
    inscripciones = Inscripcion.query.all()
    return render_template('index.html', estudiantes=estudiantes, materias=materias, inscripciones=inscripciones)

@main.route('/enroll', methods=['GET', 'POST'])
def enroll():
    if request.method == 'POST':
        estudiante_id = request.form.get('estudiante_id')
        materia_id = request.form.get('materia_id')
        
        if estudiante_id and materia_id:
            inscripcion = Inscripcion(estudiante_id=estudiante_id, materia_id=materia_id)
            db.session.add(inscripcion)
            db.session.commit()
            return redirect(url_for('main.index'))
    
    estudiantes = Estudiante.query.all()
    materias = Materia.query.all()
    return render_template('enroll.html', estudiantes=estudiantes, materias=materias)

@main.route('/seed')
def seed():
    # Helper to seed data if empty
    if not Estudiante.query.first():
        est1 = Estudiante(nombre='Juan Perez', legajo='A001')
        est2 = Estudiante(nombre='Maria Gomez', legajo='A002')
        est3 = Estudiante(nombre='Carlos Lopez', legajo='A003')
        db.session.add_all([est1, est2, est3])
        
    if not Materia.query.first():
        mat1 = Materia(nombre='Matematicas', codigo='MAT101')
        mat2 = Materia(nombre='Historia', codigo='HIS101')
        mat3 = Materia(nombre='Fisica', codigo='FIS101')
        db.session.add_all([mat1, mat2, mat3])
        
    db.session.commit()
    return "Database seeded with initial data! <a href='/'>Go Home</a>"
