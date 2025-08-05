from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///torneo.db'
db = SQLAlchemy(app)

class Equipo(db.Model):
    __tablename__ = 'equipos'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)

class Partido(db.Model):
    __tablename__ = 'partidos'
    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.Date, nullable=False)
    hora = db.Column(db.Time, nullable=False)
    disciplina = db.Column(db.String(50), nullable=False)
    equipo_a_id = db.Column(db.Integer, db.ForeignKey('equipos.id'))
    equipo_b_id = db.Column(db.Integer, db.ForeignKey('equipos.id'))
    resultado_a = db.Column(db.Integer)
    resultado_b = db.Column(db.Integer)
    cancha = db.Column(db.String(50))

    equipo_a = db.relationship('Equipo', foreign_keys=[equipo_a_id])
    equipo_b = db.relationship('Equipo', foreign_keys=[equipo_b_id])

@app.route('/fixture/<disciplina>')
def fixture(disciplina):
    partidos = Partido.query.filter_by(disciplina=disciplina).order_by(Partido.fecha, Partido.hora)
    return render_template('fixture.html', partidos=partidos, disciplina=disciplina)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/nosotros')
def nosotros():
    return render_template("nosotros.html")

@app.route('/informacion')
def informacion():
    return render_template("informacion.html")

@app.route('/entradas')
def entradas():
    return render_template("entradas.html")

@app.route('/login')
def login():
    return render_template("login.html")

@app.route('/deportes')
def deportes():
    return render_template("deportes.html")

@app.route('/entrada-general')
def entrada_general():
    return render_template("entrada-general.html")
@app.route('/inscripcion-equipo')
def inscripcion_equipo():
    return render_template("inscripcion-equipo.html")
if __name__ == '__main__':
    app.run(debug=True)
