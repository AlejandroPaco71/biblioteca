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
        return f"Autor: nombre = {self.nombre}, nacionalidad = {self.nacionalidad}"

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
        return f"Genero: tipo = {self.nombre}"


#funcion para iniciar la base dedatos
def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creado satisfactoriamente")


def insertar_datos():
    with app.app_context():
        # Creamos autores
        a1 = Autor(nombre="Gabriel García Márquez", nacionalidad="Colombiana")
        a2 = Autor(nombre="J.R.R. Tolkien", nacionalidad="Británica")
        a3 = Autor(nombre="Isabel Allende", nacionalidad="Chilena")
        a4 = Autor(nombre="Stephen King", nacionalidad="Estadounidense")

        # Creamos géneros
        g1 = Genero(nombre="Realismo Mágico")
        g2 = Genero(nombre="Fantasía")
        g3 = Genero(nombre="Novela")
        g4 = Genero(nombre="Aventura")
        g5 = Genero(nombre="Drama")
        g6 = Genero(nombre="Horror")

        # Creamos libros (asignando el objeto autor directamente)
        l1 = Libro(titulo="Cien Años de Soledad", anio=1967, autor=a1)
        l2 = Libro(titulo="El Hobbit", anio=1937, autor=a2)
        l3 = Libro(titulo="La Casa de los Espíritus", anio=1982, autor=a3)
        l4 = Libro(titulo="It (Eso)", anio=1986, autor=a4)
        l5 = Libro(titulo="El Silmarillion", anio=1977, autor=a2)

        # Asociaciones Libro-Género (Relación N a M)
        l1.generos.extend([g1, g3, g5])      
        l2.generos.extend([g2, g4])          
        l3.generos.extend([g1, g5])          
        l4.generos.extend([g6, g3])          
        l5.generos.append(g2)                

        # Guardamos en la base de datos 
        db.session.add_all([a1, a2, a3, a4, g1, g2, g3, g4, g5, g6, l1, l2, l3, l4, l5])
        db.session.commit()
        
        print("Se inserto datos a la base de datos con éxito!")

def consultar_datos():
    with app.app_context():
        print("\n ------- Listar Autores y sus Obras ----------")
        autores = Autor.query.all()
        for autor in autores:
            print(f"\n  {autor} \n Sus libros son: ")
            for libro in autor.libro:
                print(f"  + {libro.titulo}")
                
        print("\n ---------- Listar Generos y sus Libros ----------")
        generos = Genero.query.all()
        for genero in generos:
            print(f"\n {genero} \n Pertenecen: ")
            for libro in genero.libros:
                print(f"   + {libro}")
                
def actualizar_datos():
    with app.app_context():
        print("\n ------- Actualizacion de libros -----------")
        #actualizamos el libro dell id = 1
        libro = Libro.query.filter_by(id=1).first()
        if libro:
            libro.titulo = "Ciudad de perros"
            db.session.commit()
            print("Se actualizo el titulo del libro")
        else:
            print("No se encontro el libro")

def eliminar_datos():
    with app.app_context():
        print("\n ---------- Eliminacion de un Autor -------------")
        #Eliminamos al autor con id 2
        autor = Autor.query.filter_by(id=2).first()
        if autor:
            db.session.delete(autor)
            db.session.commit()
            print("Se elimino al Autor")
        else:
            print("No se encontro al Autor")

    
        
if __name__ == "__main__":
    #init_db()
    #insertar_datos()
    #consultar_datos()
    #actualizar_datos()
    eliminar_datos()
