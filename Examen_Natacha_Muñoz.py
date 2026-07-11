# Menu Principal

def leer_opcion():
    """Lee y valida la opción del menú principal."""
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

# Opcion 1
def unidades_categoria(categoria, productos, stock):
    """Calcula y muestra el total de unidades disponibles para una categoría."""
    total = 0
    for codigo, datos in productos.items():
        if datos[1].lower() == categoria.lower():
            total += stock[codigo][1]
    print(f"El total de unidades disponibles es: {total}")


# Opcion 2
def busqueda_precio(p_min, p_max, productos, stock):
    """Busca productos dentro de un rango de precios que tengan stock."""
    encontrados = []
    for codigo, datos_stock in stock.items():
        precio = datos_stock[0]
        unidades = datos_stock[1]
        
        if p_min <= precio <= p_max and unidades > 0:
            nombre = productos[codigo][0]
            encontrados.append(f"{nombre}--{codigo}")
            
    if encontrados:
        encontrados.sort()
        print(f"Los productos encontrados son: {encontrados}")
    else:
        print("No hay productos en ese rango de precios.")

#Opcion 3 y 5
def obtener_codigo_real(codigo, diccionario):
    """Función auxiliar para obtener la clave respetando mayúsculas/minúsculas de entrada original,
    pero evaluando sin distinguir capitalización."""
    for k in diccionario.keys():
        if k.upper() == codigo.upper():
            return k
    return None

def buscar_codigo(codigo, stock):
    """Retorna True si el código existe, False si no."""
    return obtener_codigo_real(codigo, stock) is not None

def actualizar_precio(codigo, nuevo_precio, stock):
    """Actualiza el precio si el producto existe."""
    if buscar_codigo(codigo, stock):
        clave = obtener_codigo_real(codigo, stock)
        stock[clave][0] = nuevo_precio
        return True
    return False

def eliminar_producto(codigo, productos, stock):
    """Elimina el producto de ambos diccionarios si existe."""
    if buscar_codigo(codigo, stock):
        clave = obtener_codigo_real(codigo, stock)
        del productos[clave]
        del stock[clave]
        return True
    return False

#Opcion 4
def val_codigo(codigo, stock):
    return bool(codigo and not codigo.isspace() and not buscar_codigo(codigo, stock))

def val_texto(texto):
    return bool(texto and not texto.isspace())

def val_peso(peso_kg):
    try:
        return float(peso_kg) > 0
    except ValueError:
        return False

def val_booleano(opcion):
    return opcion.lower() in ['s', 'n']

def val_precio(precio):
    try:
        return int(precio) > 0
    except ValueError:
        return False

def val_unidades(unidades):
    try:
        return int(unidades) >= 0
    except ValueError:
        return False

def agregar_producto(codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades, productos, stock):
    """Agrega un nuevo producto a los diccionarios."""
    if buscar_codigo(codigo, stock):
        return False
    
    codigo_upper = codigo.upper()
    productos[codigo_upper] = [
        nombre, 
        categoria, 
        marca, 
        float(peso_kg), 
        es_importado.lower() == 's', 
        es_para_cachorro.lower() == 's'
    ]
    stock[codigo_upper] = [int(precio), int(unidades)]
    return True


#Diccionarios
productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False], 
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False]
} 

stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3]
}


while True:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=====================================")
    
    opcion = leer_opcion()
    
    if opcion == 1:
        categoria = input("Ingrese categoría a consultar: ")

        unidades_categoria(categoria, productos, stock)
        
    elif opcion == 2:
        while True:
            try:
                p_min_str = input("Ingrese precio mínimo: ")
                p_min = int(p_min_str)
                p_max_str = input("Ingrese precio máximo: ")
                p_max = int(p_max_str)
                
                if p_min >= 0 and p_max >= p_min:
                    busqueda_precio(p_min, p_max, productos, stock)
                    break
                else:
                    print("Los precios deben ser positivos y el mínimo menor o igual al máximo.")
            except ValueError:
      
                print("Debe ingresar valores enteros")
                
    elif opcion == 3:
        while True:
            codigo = input("Ingrese código del producto: ")
            try:
                nuevo_precio = int(input("Ingrese nuevo precio: "))
                if nuevo_precio > 0:
                    if actualizar_precio(codigo, nuevo_precio, stock):
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                else:
                    print("El precio debe ser un número entero mayor que cero.")
            except ValueError:
                print("Debe ingresar un valor entero válido para el precio.")
            
            continuar = input("¿Desea actualizar otro precio (s/n)?: ")
            if continuar.lower() != 's':
                break
                
    elif opcion == 4:
        codigo = input("Ingrese código del producto: ")
       
        if not val_codigo(codigo, stock):
            print("Error: Código inválido o ya existe.")
            continue
            
        nombre = input("Ingrese nombre: ")
        if not val_texto(nombre):
            print("Error: El nombre no puede estar vacío.")
            continue
            
        categoria = input("Ingrese categoría: ")
        if not val_texto(categoria):
            print("Error: La categoría no puede estar vacía.")
            continue
            
        marca = input("Ingrese marca: ")
        if not val_texto(marca):
            print("Error: La marca no puede estar vacía.")
            continue
            
        peso_kg = input("Ingrese peso (kg): ")
        if not val_peso(peso_kg):
            print("Error: El peso debe ser un número mayor que cero.")
            continue
            
        es_importado = input("¿Es importado? (s/n): ")
        if not val_booleano(es_importado):
            print("Error: Debe ingresar 's' o 'n'.")
            continue
            
        es_para_cachorro = input("¿Es para cachorro? (s/n): ")
        if not val_booleano(es_para_cachorro):
            print("Error: Debe ingresar 's' o 'n'.")
            continue
            
        precio = input("Ingrese precio: ")
        if not val_precio(precio):
            print("Error: El precio debe ser un entero mayor que cero.")
            continue
            
        unidades = input("Ingrese unidades: ")
        if not val_unidades(unidades):
            print("Error: Las unidades deben ser un entero mayor o igual a cero.")
            continue
        
        
        if agregar_producto(codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades, productos, stock):
            print("Producto agregado")
        else:
            print("El código ya existe")
            
    elif opcion == 5:
        codigo = input("Ingrese código del producto: ")
       
        if eliminar_producto(codigo, productos, stock):
            print("Producto eliminado")
        else:
            print("El código no existe")
            
    elif opcion == 6:
        print("Programa finalizado.")
        break