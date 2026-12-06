def calcular_precio_final(nombre, categoria, precio_base, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto aplicando un 15% de descuento
    si pertenece a la categoría objetivo y su precio base supera el umbral.
    """
    if categoria.strip().lower() == categoria_objetivo.strip().lower() and precio_base > umbral_precio:
        precio_final = precio_base * (1 - 0.15)
        aplico_descuento = True
    else:
        precio_final = precio_base
        aplico_descuento = False

    return precio_final, aplico_descuento


def mostrar_reporte_menu(menu, categoria_objetivo, umbral_precio):
    """
    Recorre la matriz del menú y muestra el reporte de precios.
    """
    print("=" * 75)
    print(f"PROMOCIÓN ACTIVA: 15% de descuento en '{categoria_objetivo}' con precio > ${umbral_precio:,.0f}")
    print("=" * 75)
    print(f"{'Producto':<25} {'Categoría':<15} {'Base':>12} {'Final':>12} {'Promo':>8}")
    print("-" * 75)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final, aplico_descuento = calcular_precio_final(
            nombre, categoria, precio_base, categoria_objetivo, umbral_precio
        )
        estado_promo = "15% OFF" if aplico_descuento else "No"

        print(f"{nombre:<25} {categoria:<15} ${precio_base:>11,.0f} ${precio_final:>11,.0f} {estado_promo:>8}")

    print("=" * 75)


def main():
    # Matriz: [Nombre del producto, Categoría, Precio base] (6 productos, varias categorías)
    menu_restaurante = [
        ["Hamburguesa Doble", "Hamburguesas", 28000],
        ["Hamburguesa Clásica", "Hamburguesas", 18000],
        ["Pizza Margarita", "Pizzas", 32000],
        ["Lasagna Bolognesa", "Pastas", 26000],
        ["Jugo Natural en Leche", "Bebidas", 9000],
        ["Postre de Tres Leches", "Postres", 12000],
    ]

    categoria_objetivo = "Hamburguesas"
    umbral_precio = 20000

    mostrar_reporte_menu(menu_restaurante, categoria_objetivo, umbral_precio)


if __name__ == "__main__":
    main()