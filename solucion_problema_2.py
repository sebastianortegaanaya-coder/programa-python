menu = [
    ["Hamburguesa clásica", "Platos fuertes", 28000],
    ["Pizza margarita", "Platos fuertes", 35000],
    ["Ensalada César", "Entradas", 18000],
    ["Sopa de tomate", "Entradas", 12000],
    ["Limonada natural", "Bebidas", 7000],
    ["Jugo de mora", "Bebidas", 8500],
    ["Tiramisú", "Postres", 15000],
    ["Brownie con helado", "Postres", 14000],
]

CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PRECIO = 25000
DESCUENTO = 0.15 


def calcular_precio_final(categoria, precio_base,
                          categoria_objetivo=CATEGORIA_OBJETIVO,
                          umbral=UMBRAL_PRECIO,
                          descuento=DESCUENTO):
   
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base * (1 - descuento)
    return precio_base


def mostrar_menu(menu):
    print(f"Categoría objetivo: {CATEGORIA_OBJETIVO} | "
          f"Umbral: ${UMBRAL_PRECIO:,} | Descuento: {int(DESCUENTO * 100)} %\n")
    print(f"{'Producto':<25}{'Precio base':>14}{'Precio final':>16}  Promoción")
    print("-" * 65)

    for nombre, categoria, precio_base in menu:
        precio_final = calcular_precio_final(categoria, precio_base)
        aplica = "Sí (-15 %)" if precio_final < precio_base else "No"
        print(f"{nombre:<25}${precio_base:>12,.0f}${precio_final:>14,.0f}  {aplica}")


mostrar_menu(menu)