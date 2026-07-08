
juegos = {
'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True,
'NovaStudio'],
'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False,
'BrightWorks'],
'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True,
'OrionGames'],
'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True,
'VelocityLab'],
'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False,
'GreenSeed'],
'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False,
'IronGate'],
}


inventario = {
'G001': [9990, 7],
'G002': [19990, 0],
'G003': [42990, 3],
'G004': [14990, 5],
'G005': [17990, 9],
'G006': [39990, 2],
}

def stock_plataforma(plataforma):
    cont=0
    for a in juegos:
        if a==plataforma:
            cont+1
        print(cont)

def busqueda_precio(Pre_min,Pre_Max):
    juegos_en_rango=()
    for i in inventario.items():
        if i>= Pre_min and i <=Pre_Max:
            print("")
        else:
            juegos_en_rango



def actualizar_precio(codigo,nuevo_precio):
    for codigo in inventario.items():
        if codigo:
            while True:
                try:
                    nuevo_precio=int(input("Ingrese El Precio Nuevo: "))
                    while nuevo_precio>=0:
                        nuevo_precio=int(input("Numeros enteros y mayores a 0, intente nuevamente: "))
                    break
                except ValueError:
                    print("Error")


def agregar_juego(codigo,titulo,plataforma,genero,clasificacion,multiplayer,editor,precio,stock):
    codigo=input("Ingrese el codigo: ").upper
    while juegos(codigo) in juegos.items():
        codigo=input("Ingrese un codigo no existente: ")

    titulo=input("Ingrese el titulo: ")
    while titulo==" ":
        titulo=input("Ingrese el titulo: ")
    plataforma=input("Ingrese la plataforma: ")
    while plataforma==" ":
        plataforma=input("Ingrese la plataforma: ")
    genero=input("Ingrese el genero: ")
    while genero==" ":
        genero=input("Ingrese el genero: ")
    clasificacion=input("Ingrese la clasificacion: ")
    while clasificacion==" ":
        clasificacion=input("Ingrese la clasificacion:")
    multiplayer=input("es multiplayer? s/n: ")
    while multiplayer != "si" or multiplayer != "no":
        multiplayer("ingrese solo las respuestas si y no ")
    if multiplayer=="si":
        multiplayer=True
    elif multiplayer=="no":
        multiplayer=False
    editor=input("Ingrese el editor")
    precio=int(input("Ingrese el precio: "))
    while precio<=0:
        precio=int(input("solo numeros enteros positivos y mayor a 0"))
    stock=int(input("Ingrese el stock del juego"))
    while stock<=0:
        stock=int(input("El stock no puede ser menor o igual a 0"))
    juegos[codigo][titulo,plataforma,genero,clasificacion,multiplayer,editor]
    inventario[codigo][precio,stock]



def eliminar_juego(codigo):
    for i in juegos.items():
        if codigo:
            del juegos(codigo)
            del inventario(codigo)
            print("Juego Eliminado")
        else:
            print("Codigo Invalido")


def menu():
    while True:
        try:
            print("========== MENÚ PRINCIPAL ==========")
            print("1.-Stock Por Plataforma")
            print("2.-Busqueda De Juegos Por Rango De Precio")
            print("3.-Actualizar Precio De Juego")
            print("4.-Agregar Juego")
            print("5.-Eliminar Juego")
            print("6.-Salir")
            print("=====================================")
            op=int(input())
        except ValueError as E:
            print(f"Error {E}")
        match op:
            case 1:
                plataforma=input("ingrese la plataforma:")
                stock_plataforma(plataforma)
            case 2:
                try:
                    precio_minimo=int(input("Ingrese el precio minimo"))
                    precio_maximo=int(input("Ingrese el precio maximo"))
                    while precio_minimo > precio_maximo:
                        print("el precio minimo no puede ser mayor al precio maximo")
                        precio_minimo=int(input("Ingrese el precio minimo"))
                        precio_maximo=int(input("Ingrese el precio maximo"))
                    break
                except ValueError:
                    print("Error")
                busqueda_precio()
            case 3:
                actualizar_precio()
            case 4:
                agregar_juego()
            case 5:
                eliminar_juego()
            case 6: 
                print("Programa finalizado")
                break
            case _:
                print("Opcion Invalida")
