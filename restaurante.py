# ==============================
# PROGRAMA MENU DE RESTAURANTE
# ==============================

# MATRIZ:
# [Nombre del Producto, Categoria, Precio Base]

menu = [
    ["Hamburguesa", "Comida Rapida", 18000],
    ["Pizza", "Comida Rapida", 25000],
    ["Ensalada", "Saludable", 15000],
    ["Jugo Natural", "Bebida", 8000],
    ["Pasta", "Italiana", 30000],
    ["Helado", "Postre", 12000]
]

# Categoria objetivo para el descuento
categoria_objetivo = "Comida Rapida"

# Umbral mínimo para aplicar descuento
umbral = 20000


# FUNCION PARA CALCULAR EL PRECIO FINAL
def calcular_precio_final(categoria, precio):

    # Si cumple las condiciones
    if categoria == categoria_objetivo and precio > umbral:

        descuento = precio * 0.15
        precio_final = precio - descuento

    # Si no cumple condiciones
    else:
        precio_final = precio

    return precio_final


# MOSTRAR RESULTADOS
print("========= MENU DEL RESTAURANTE =========\n")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Categoria:", categoria)
    print("Precio Base: $", precio_base)
    print("Precio Final: $", precio_final)
    print("-----------------------------------")