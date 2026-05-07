from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///biblioteca.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

#definicion del modelo n -m 
libro_genero = db.Table(
    "libro_genero",
    db.Column("libro_id",db.Integer, db.ForeignKey('libros.id'), primary_key=True),
    db.Column("genero_id",db.Integer, db.ForeignKey('generos.id'), primary_key=True)
)

# definicion del modelo
class Autor(db.Model):
    __tablename__ = "autores"
    id = db.Column(db.Integer,primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    nacionalidad = db.Column(db.String(100), nullable=True)
    
    #Para relacion 1 a n Libros a autor
    libro = db.relationship('Libro', back_populates='autor', cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"Libro: nombre = {self.titulo}, nacionalidad = {self.nacionalidad}"
    
    

class Libro(db.Model):
    __tablename__ = "libros"
    id = db.Column(db.Integer,primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    anio = db.Column(db.Integer, nullable=False)
    #Llave forania
    autor_id = db.Column(db.Integer, db.ForeignKey('autores.id'))
    
    #Para relacion 1 a n Libros a autor
    autor = db.relationship('Autor', back_populates='libro')
    
    #Para relacion n a m libro a genero
    generos = db.relationship('Genero',secondary=libro_genero, back_populates='libros')
    
    def __repr__(self):
        return f"Libro: titulo = {self.titulo}, año = {self.anio}, autor = {self.autor.nombre}"
    

class Genero(db.Model):
    __tablename__ = "generos"
    id = db.Column(db.Integer,primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    
    #Para relacion n a m libro a genero
    libros = db.relationship('Libro',secondary=libro_genero, back_populates='generos')
    
    def __repr__(self):
        return f"Libro: nombre = {self.titulo}, nacionalidad = {self.nacionalidad}"


#funcion para iniciar la base dedatos
def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creado satisfactoriamente")
        
        
if __name__ == "__main__":
    init_db()