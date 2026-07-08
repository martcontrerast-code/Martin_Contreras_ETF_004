juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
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
    plataforma=input("Ingrese plataforma a consultar:")
    stock= 0
    for codigo, juego in juegos.items():
        if juego[1].lower() == plataforma.lower():
            stock += inventario[codigo][1]
    if stock > 0:
        print("El total de stock disponibles es",stock)
    else:
        print("no hay juegos disponibles")
def busqueda_precio(p_min, p_max):
     p_min=int(input("ingrese el precio minimo"))
     p_max=int(input("ingrese el precio maximo"))
     for codigo, juego in juegos.items():
         precio=inventario[codigo][0]
         if p_min <= precio <= p_max:
             print(f"Codigo: {codigo}, Titulo: {juego[0]}, precio: {precio}")
def actualizar_precio(codigo, nuevo_precio):
    codigo=input("ingrese el codigo del juego a actualizar:")
    if codigo in inventario:
        nuevo_precio=int(input("ingrese el nuevo precio"))
        inventario[codigo][0]= nuevo_precio
        print(f"precio del juego {juegos[codigo][0]} actualizando a {nuevo_precio}")
        print("¿Desea actualizar otro precio (s/n)?")
        r= input().upper()
        if r == "n":
            print("Precio actualizado")
        elif r == "s":
            actualizar_precio(codigo, nuevo_precio)
        else:
            print("El código no existe")
        

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    ()
    #me bloquee profe no supe hacerlo 
def eliminar_juego(codigo):
    codigo= input("ingrese el codigo del juego a eliminar:")
    if codigo in juegos:
        del juegos[codigo]
        del inventario[codigo]
        print("juego con codigo ",codigo," eliminado")
        return True

while True:
    try:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Stock por plataforma")
        print("2. Búsqueda de juegos por rango de precio")
        print("3. Actualizar precio de juego")
        print("4. Agregar juego")
        print("5. Eliminar juego")
        print("6. Salir")
        print("=====================================")
        op=int(input("porfavor ingrese una opcion: "))
        match op:
                case 1:
                    stock_plataforma("plataforma")
                case 2:
                    busqueda_precio("p_min","p_max")
                case 3:
                     actualizar_precio("codigo", "nuevo_precio")
                case 4:
                     agregar_juego("codigo", "titulo", "plataforma", "genero", "clasificacion", "multiplayer", "editor", "precio", "stock")
                case 5:
                     eliminar_juego("codigo")
                case 6:
                  print("Programa finalizado")
                  break
                case _:
                  print("opcion invalida")
    except Exception as e:
         print("Debe seleccionar una opción válida", e)
        