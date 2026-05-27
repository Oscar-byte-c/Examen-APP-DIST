import xmlrpc.client

cliente = xmlrpc.client.ServerProxy("http://localhost:8000/") 
print("Menú Principal")
print("1. Listar Peliculas")
print("2. Crear_pelicula")
print("3. Actualizar películas")
print("4. Eliminar películas")
print("5. Salir del sistema")

op = input("Ingresa la opcion: ").strip()

if op == "1":
    resultado = cliente.listar()
    print("\n--- Lista de Películas ---")
    for p in resultado:
        print(f"ID: {p['id']} | Nombre: {p['nombre']} | Género: {p['genero']}")
elif op == "2":
    nombre = print(input("Agrege el nombre de la pelicula nueva: "))
    genero = print(input("Agrege el genero de la pelicula nueva: "))
    resultado = cliente.agregar(nombre, genero)
    print(resultado)
elif op == "3":
    id_nu= print(input("Ingrese el id de la pelicula que quiere modificar: "))
    nombre = print(input("Agrege el nuevo nombre de la pelicula : "))
    genero = print(input("Agrege el nuevo genero de la pelicula : "))
    resultado = cliente.actulizar(id_nu, nombre, genero)
    print(resultado)
elif op == "5":
    id_nu= print(input("Ingrese el id de la pelicula que quiera eliminar: "))
    resultado = cliente.eliminar(id_nu)
    print(resultado)
elif op == "6":
    exit()

else:
    print("Operación no válida.")