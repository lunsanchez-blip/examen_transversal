prendas = {
    'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
    'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
    'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
    'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
    'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
    'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False],  
}

bodega = {
    'S001': [7990, 12],
    'S002': [19990, 0],
    'S003': [29990, 3],
    'S004': [24990, 6],
    'S005': [17990, 8],
    'S006': [14990, 2],
}


def validar_codigo(codigo):
    cod_limpio = codigo.strip().upper()
    return cod_limpio != "" and cod_limpio not in prendas

def validar_nombre(nombre):
    return nombre.strip() != ""

def validar_categoria(categoria):
    return categoria.strip() != ""

def validar_talla(talla):
    return talla.strip() != ""

def validar_color(color):
    return color.strip() != ""

def validar_material(material):
    return material.strip() != ""

def validar_es_unisex(es_unisex):
    return es_unisex.strip().lower() in ['s', 'n']

def validar_precio(precio):
    return precio > 0

def validar_unidades(unidades):
    return unidades >= 0


def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de prendas por rango de precio")
    print("3. Actualizar precio de prenda")
    print("4. Agregar prenda")
    print("5. Eliminar prenda")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    while True:
        entrada_opc = input("Ingrese opción: ").strip()
        if entrada_opc in ["1", "2", "3", "4", "5", "6"]:
            return int(entrada_opc)
        else:
            print("Debe seleccionar una opción válida")
            mostrar_menu()

def unidades_categoria(categoria):
    texto_buscar = categoria.strip().lower()
    acumulador_stock = 0
    
    for llave in prendas:
        if prendas[llave][1].lower() == texto_buscar:
            if llave in bodega:
                acumulador_stock += bodega[llave][1]
                
    print(f"El total de unidades disponibles es: {acumulador_stock}")

def busqueda_precio(p_min, p_max):
    if p_min < 0 or p_max < 0 or p_min > p_max:
        print("Error: Rangos de precio inválidos.")
        return

    lista_articulos = []
    for llave in bodega:
        valor_venta = bodega[llave][0]
        unidades_reales = bodega[llave][1]
        
        if p_min <= valor_venta <= p_max and unidades_reales != 0:
            if llave in prendas:
                texto_nom = prendas[llave][0]
                lista_articulos.append(f"{texto_nom}--{llave}")
                
    if len(lista_articulos) == 0:
        print("No hay prendas en ese rango de precios.")
    else:
        lista_articulos.sort()
        print(f"Las prendas encontradas son: {lista_articulos}")

def actualizar_precio(codigo, nuevo_precio):
    id_buscar = codigo.strip().upper() 
    if id_buscar in bodega:
        bodega[id_buscar][0] = nuevo_precio
        return True
    return False

def agregar_prenda(codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades):
    id_prenda = codigo.strip().upper()
    if id_prenda in prendas:
        return False
        
    bol_unisex = True if es_unisex.strip().lower() == 's' else False
    
    prendas[id_prenda] = [nombre.strip(), categoria.strip(), talla.strip(), color.strip(), material.strip(), bol_unisex]
    bodega[id_prenda] = [precio, unidades]
    return True

def eliminar_prenda(codigo):
    id_buscar = codigo.strip().upper() 
    if id_buscar in prendas:
        del prendas[id_buscar]
        if id_buscar in bodega:
            del bodega[id_buscar]
        return True
    return False


while True:
    mostrar_menu()
    num_opcion = leer_opcion()
    
    if num_opcion == 1:
        cat_usuario = input("Ingrese categoría a consultar: ")
        unidades_categoria(cat_usuario)
        
    elif num_opcion == 2:
        while True:
            try:
                monto_min = int(input("Ingrese precio mínimo: "))
                monto_max = int(input("Ingrese precio máximo: "))
                
                if monto_min < 0 or monto_max < 0:
                    print("Los precios deben ser mayores o iguales a cero.")
                    continue
                if monto_min > monto_max:
                    print("El precio mínimo no puede ser mayor al precio máximo.")
                    continue
                break
            except ValueError:
                print("Debe ingresar valores enteros")
                
        busqueda_precio(monto_min, monto_max)
        
    elif num_opcion == 3:
        while True:
            id_ingresado = input("Ingrese código de la prenda: ")
            try:
                precio_ingresado = int(input("Ingrese nuevo precio: "))
                if precio_ingresado <= 0:
                    print("Alerta: El monto ingresado debe ser mayor a cero.")
                    continue
            except ValueError:
                print("Alerta: El valor del precio debe ser un número entero.")
                continue
                
            if actualizar_precio(id_ingresado, precio_ingresado):
                print("Precio actualizado")
            else:
                print("El código no existe")
                
            respuesta_bucle = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
            if respuesta_bucle != "s":
                break
                
    elif num_opcion == 4:
        cod_form = input("Ingrese código de la prenda: ")
        nom_form = input("Ingrese nombre: ")
        cat_form = input("Ingrese categoría: ")
        talla_form = input("Ingrese talla: ")
        color_form = input("Ingrese color: ")
        mat_form = input("Ingrese material: ")
        uni_form = input("¿Es unisex? (s/n): ")
        
        try:
            precio_form = int(input("Ingrese precio: "))
        except ValueError:
            precio_form = -1
            
        try:
            und_form = int(input("Ingrese unidades: "))
        except ValueError:
            und_form = -1

        if not validar_codigo(cod_form):
            print("Aviso: El campo de código no puede quedar vacío o ya existe en el sistema.")
        elif not validar_nombre(nom_form):
            print("Aviso: El campo de nombre no puede quedar vacío.")
        elif not validar_categoria(cat_form):
            print("Aviso: El campo de categoría no puede quedar vacío.")
        elif not validar_talla(talla_form):
            print("Aviso: El campo de talla no puede quedar vacío.")
        elif not validar_color(color_form):
            print("Aviso: El campo de color no puede quedar vacío.")
        elif not validar_material(mat_form):
            print("Aviso: El campo de material no puede quedar vacío.")
        elif not validar_es_unisex(uni_form):
            print("Aviso: Únicamente se permite ingresar 's' o 'n'.")
        elif not validar_precio(precio_form):
            print("Aviso: El valor numérico del precio debe superar el cero.")
        elif not validar_unidades(und_form):
            print("Aviso: Las unidades del stock no pueden ser inferiores a cero.")
        else:
            if agregar_prenda(cod_form, nom_form, cat_form, talla_form, color_form, mat_form, uni_form, precio_form, und_form):
                print("Prenda agregada")
            else:
                print("El código ya existe")
            
    elif num_opcion == 5:
        cod_eliminar = input("Ingrese código de la prenda a eliminar: ")
        if eliminar_prenda(cod_eliminar):
            print("Prenda eliminada")
        else:
            print("El código no existe")
            
    elif num_opcion == 6:
        print("Programa finalizado.")
        break