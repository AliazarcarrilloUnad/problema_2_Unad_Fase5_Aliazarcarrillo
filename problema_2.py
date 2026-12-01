# Fase 5 - Evaluacion Final POA - Unad
# Problema 2: Gestion de promociones en el menu de un restaurante
# Estudiante: Aliazar Carrillo Alvarado - Ingenieria de sistemas
# Grupo: 213022_760


# Esta funcion me calculara el precio final de un producto segun la logica de mi negocio
def calcular_precio_final(
    producto, categoria, precio_base, categoria_objetivo, umbral_precio
):
  # Verificamos si pertenece a la categoria objetivo y si supera el umbral de precio
  if (
      categoria.lower() == categoria_objetivo.lower()
      and precio_base > umbral_precio
  ):
    descuento = precio_base * 0.15
    precio_final = precio_base - descuento
  else:
    # Si no cumple ambas condiciones, se mantiene el precio base
    precio_final = precio_base
  return precio_final


# Planteamos una matriz con 6 productos de diferentes categorias: [Nombre del producto, Categoria, Precio base]
menu_restaurante = [
    ["Bandeja Paisa", "Platos Fuertes", 32000],
    ["Asado Huilense", "Platos Fuertes", 37000],
    ["Sancocho de Gallina Criolla" , "Platos Fuertes", 24000],
    ["Limonada de Coco", "Bebidas", 9500],
    ["Jugo Natural en Agua", "Bebidas", 6000],
    ["Cheesecake de Maracuya", "Postres", 12000],
    ["Patacones con Hogao", "Entradas", 11000],
]

# Planteamos parametros previos de la promocion
categoria_promocion = "Platos Fuertes"
umbral_minimo = 25000

# Nuestra salida: Informe con nombre del producto, precio base y precio final
print("=== INFORME DE PROMOCIONES DEL MENU ===")
print(
    f"Condicion: 15% de descuento en '{categoria_promocion}' con precio mayor a"
    f" ${umbral_minimo:,.0f}\n"
)

for fila in menu_restaurante:
  nombre = fila[0]
  categoria = fila[1]
  precio_base = fila[2]

  precio_final = calcular_precio_final(
      nombre, categoria, precio_base, categoria_promocion, umbral_minimo
  )

  print(f"Producto: {nombre}")
  print(f"  Precio base : ${precio_base:,.0f}")
  print(f"  Precio final: ${precio_final:,.0f}")
  print("-" * 40)