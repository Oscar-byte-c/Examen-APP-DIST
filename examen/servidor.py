from xmlrpc.server import SimpleXMLRPCServer

peliculas = [
{"id": 1, "nombre": "Matrix", "genero": "Acción"},
{"id": 2, "nombre": "Matrix2", "genero": "Acción"}
]

def listar_peliculas():
    return peliculas


def crear_pelicula(nombre, genero):
    for i in peliculas:
        if i["nombre"].lower() == nombre.lower():
            return "Error: La película ya está agregada."

    nuevo_id = peliculas[-1]["id"] + 1 if peliculas else 1

    nueva_pelicula = {"id": nuevo_id, "nombre": nombre, "genero": genero}
    peliculas.append(nueva_pelicula)
    return f"Película '{nombre}' agregada (ID: {nuevo_id})."


def actualizar_pelicula(id_nu, nombre, genero):
    for i in peliculas:
        if i["id"] == id_nu:
            i["nombre"] = nombre
            i["genero"] = genero
        return f"Película con ID {id_nu} actualizada con éxito."

    return f"ID {id_nu} no encontrado."


def eliminar_pelicula(id_nu):
    for i in peliculas:
        if i["id"] == id_nu:
            peliculas.remove(i)
            return f"Película con ID {id_nu} eliminada correctamente."

    return f"ID {id_nu} no encontrado."


servidor = SimpleXMLRPCServer(("localhost", 5000))

servidor.register_function(listar_peliculas, "listar")
servidor.register_function(crear_pelicula, "agregar")
servidor.register_function(actualizar_pelicula, "actualizar")
servidor.register_function(eliminar_pelicula, "eliminar")

servidor.serve_forever()