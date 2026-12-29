

from Conjuntos.modelos import Conjunto_General, Conjunto, Comparadores, Operador, Pertenencia
from Conjuntos.operaciones import OperacionSubconjunto, OperacionConjunto, OperacionPertenencia, Elemento

from Conjuntos.validaciones import expresion

from check_parentesis import Parentesis

# from Logica.modelos import Logica, Proposicion, Operador
# from Logica.operaciones import  Operacion
# from Logica.validaciones import expresion


# 1. Creamos conjuntos (incluyendo uno vacío y otro con los mismos elementos que A en distinto orden)
A = Conjunto("A", [1, 2, 2, 3])
A_desordenado = Conjunto("A_copia", [3, 1, 2, 2])
B = Conjunto("B", [4, 5])
vacio = Conjunto("Ø", [])



union = Operador("∪")
inter = Operador("∩")
dif = Operador("-")
dif_sim = Operador("Δ")
sub = Comparadores("⊆")
pert = Pertenencia("∈")
x = Elemento(1)

abre = Parentesis("(")
cierra = Parentesis(")")

# 2. Casos de prueba usando directamente expresion(...)
casos_simplificacion = [
    # --- SIMPLIFICACIONES DE UNIÓN ---
    ("Union con vacio derecha (A U Ø)", [A, union, vacio]),
    ("Union con vacio izquierda (Ø U A)", [vacio, union, A]),
    ("Union mismo conjunto (A U A)", [A, union, A_desordenado]),

    # --- SIMPLIFICACIONES DE INTERSECCIÓN ---
    ("Interseccion con vacio (A n Ø)", [A, inter, vacio]),
    ("Interseccion mismo conjunto (A n A)", [A, inter, A]),

    # --- SIMPLIFICACIONES DE DIFERENCIA Y SIMÉTRICA ---
    ("Diferencia vacio izquierda (Ø - A)", [vacio, dif, A]),
    ("Diferencia vacio derecha (A - Ø)", [A, dif, vacio]),
    ("Diferencia mismo conjunto (A - A)", [A, dif, A_desordenado]),
    ("Diferencia simetrica vacio (Ø Δ A)", [vacio, dif_sim, A]),
    ("Diferencia simetrica mismo conjunto (A Δ A)", [A, dif_sim, A]),

    # --- SIMPLIFICACIONES EN CASCADA (Varias vueltas del while) ---
    ("Cascada 1: ((A - A) U (B n Ø))", [abre, A, dif, A, cierra, union, abre, B, inter, vacio, cierra]),
    ("Cascada 2: ((A U B) n Ø)", [abre, A, union, B, cierra, inter, vacio]),
    ("Cascada 3: (A U (B - B))", [A, union, abre, B, dif, B, cierra]),

    # --- EXPRESIÓN QUE NO SE PUEDE SIMPLIFICAR ---
    ("Sin simplificacion posible (A U B)", [A, union, B]),
]

print("--- INICIANDO PRUEBAS DE SIMPLIFICADOR (CONJUNTOS) ---\n")

for nombre, tokens in casos_simplificacion:
    print(f"Probando: {nombre}")
    exp = expresion(tokens)
    resultado = exp.evaluar()
    print(f"  Resultado final: {resultado}\n")