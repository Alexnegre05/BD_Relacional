
from check_parentesis import Parentesis, limpiar_parentesis, comprovar_parentesis

from Conjuntos.modelos import Operador, Comparadores, Conjunto, Conjunto_General, Pertenencia, Elemento

from Conjuntos.operaciones import OperacionConjunto, OperacionPertenencia, OperacionSubconjunto

from mi_ast import AST

from Conjuntos.simplificaciones import SimplificadorArbol

class Check():


  
  __slots__ = ("array",)


  def check(self): # función que comprueba si el array es correcto; devolverá 0 si no lo es y 1 si está todo correcto

    limpiar_parentesis(self.array)

    length = len(self.array)

    if (length == 0): # Una expresión vacía tras limpiarla no es válida
      
      return 0

    if (length == 1): # si la longitud es solo 1, solo es válido si es Conjunto
      
      if (isinstance(self.array[0], Conjunto) == True):

        return 1
      
      else:

        return 0

    espero_operando = True

    parentesis = 0

    booleanos = 0  # Cuenta ∈, ∉, ⊆, ⊈

    for i, x in enumerate(self.array):

        # 1. Validamos que el objeto pertenezca a Conjuntos o Parentesis
        if isinstance(x, (Conjunto, Elemento, Operador, Pertenencia, Comparadores, Parentesis)) == False:
            
            return 0

        # 2. Operandos (Conjunto o Elemento)
        if isinstance(x, (Conjunto, Elemento)) == True:
            
            if espero_operando == False:
                
                return 0

            # Un Elemento SOLO es válido si tiene un ∈ o ∉ justo a su derecha
            if isinstance(x, Elemento) == True:
                
                if (i == length - 1) or (isinstance(self.array[i + 1], Pertenencia) == False):
                    
                    return 0

            espero_operando = False

        # 3. Operadores (Operador, Pertenencia, Comparadores)
        elif isinstance(x, (Operador, Pertenencia, Comparadores)) == True:
            
            if espero_operando == True:
                
                return 0

            # Reglas exclusivas para ∈, ∉, ⊆, ⊈
            if isinstance(x, (Pertenencia, Comparadores)) == True:
                
                booleanos = booleanos + 1

                if booleanos > 1 or parentesis > 0:
                    
                    return 0

                # Si es ∈ o ∉, a su izquierda DEBE haber un Elemento (evita (A ∪ B) ∈ C o A ∈ C)
                if isinstance(x, Pertenencia) == True and isinstance(self.array[i - 1], Elemento) == False:
                    
                    return 0

            espero_operando = True

        # 4. Paréntesis
        elif isinstance(x, Parentesis) == True:
            
            if x.parentesis == "(":
                
                if espero_operando == False:
                    
                    return 0
                
                parentesis = parentesis + 1

            else:
                
                if espero_operando == True:
                    
                    return 0
                
                parentesis = parentesis -  1

                if parentesis < 0:
                    
                    return 0

    return 1 if (parentesis == 0 and not espero_operando) else 0


          



          


class expresion(Check): # clase que usamos para definir cuándo estamos trabajando con múltiples proposiciones y operaciones

  __slots__ = ("array",)

  def __init__(self, array):

    # 1. Comprobamos si el array es nulo o está completamente vacío
    if (array is None or len(array) == 0):

      raise Exception("No hay suficientes elementos en la expresion")

    # 3. Si no está vacío y no termina en operador, ¡es válido! (ya mida 1, 2 o más elementos)
    else:
      self.array = array


  def __str__(self):

    return " ".join(str(x) for x in self.array)

  def __repr__(self):
    return f"expresion({self.array})"

  def __len__(self):

     return len(self.array)


  # función que evalúa un nodo del AST y calcula un valor
  def evaluar_nodo(self, node):

    if (node is None): # si es nulo devolvemos nulo
      return None

    # creamos estas variables para que no se tenga que estar llamando todo el rato
    derecha = node.nodo_derecha

    izquierda = node.nodo_izquierda
    
    central = node.nodo_central

    # este if es para el caso en el que tenemos el final de una rama del árbol (Conjunto o Elemento)
    if (derecha is None and izquierda is None):

      return central

    # si es un operador evaluamos la izquierda y la derecha en la función
    right = self.evaluar_nodo(derecha)
    
    left = self.evaluar_nodo(izquierda)

    # ahora que sabemos que tenemos un operador, elegimos cuál de las 3 clases de operación usar
    if (isinstance(central, Operador) == True):

      operation = OperacionConjunto(left, central, right)

    elif (isinstance(central, Pertenencia) == True):

      operation = OperacionPertenencia(left, central, right)

    elif (isinstance(central, Comparadores) == True):

      operation = OperacionSubconjunto(left, central, right)

    result = operation.resultado()

    # devolvemos directamente el resultado (será un Conjunto si fue Operador, o 1/0 si fue Pertenencia/Comparadores)
    return result



  def evaluar(self): # función que evalúa la expresión después de haber comprobado que la sintaxis es correcta

    value = self.check()

    if (value == 0):

      raise Exception("Se ha introducido una expresion erronea")
    
    else:

      ast = AST(None)

      arbol = ast.crear_ast(self.array, "operador", "parentesis")

      simplificador = SimplificadorArbol()
      
      arbol = simplificador.simplificar_general(arbol)

      result = self.evaluar_nodo(arbol)

      return result # devolvemos el Conjunto resultante o el 1/0
