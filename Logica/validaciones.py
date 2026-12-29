

from Logica.operaciones import  Proposicion, Operador, Operacion
from mi_ast import AST # importamos el AST
from Logica.modelos import Logica

from Logica.simplificaciones import SimplificadorArbol


from check_parentesis import Parentesis, limpiar_parentesis, comprovar_parentesis

from Logica.operaciones import Proposicion, Operador, Operacion

class Check(Logica):

  __slots__ = ("array",)

  def check(self): # función que comprueba si el array es correcto; devolverá 0 si no lo es y 1 si está todo correcto

    
    limpiar_parentesis(self.array)
    
    length = len(self.array)

    if (length == 0): # Una expresión vacía tras limpiarla no es válida
      
      return 0

    espero_proposicion = True # mira si hay o no proposiciones
    parentesis = 0 # cuenta el numero de parentesis

    for x in self.array:

      if isinstance(x, (Logica, Parentesis)) == False:
          
          raise Exception("Elemento no valido")

      if isinstance(x, Proposicion) == True:
          
          if espero_proposicion == False:
             
             return 0
          
          espero_proposicion = False

      elif isinstance(x, Operador) == True:
          
          if x.operador == "¬":
              
              if espero_proposicion == False: 
                 
                return 0  # Evita: p ¬
              
          else:
              
              if espero_proposicion == True: 
                 
                return 0      # Evita: ^ p  o  p ^ v
              
              espero_proposicion = True

      elif isinstance(x, Parentesis) == True:
          
          if x.parentesis == "(":
              
              if espero_proposicion == False: 
                 return 0  # Evita: p (
              
              parentesis = parentesis + 1

          else:
              
              if espero_proposicion == True:
                 
                 return 0      # Evita: ()  o  (p ^)
              
              parentesis = parentesis - 1

              if parentesis < 0: 
                 return 0          # Evita: )p

      # Es válido si cerraron todos los paréntesis y no terminamos esperando una proposición
    return 1 if (parentesis == 0 and not espero_proposicion) else 0
  
    # si hemos llegado hasta aquí significa que todo está bien, por lo que enviamos un 1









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

  def evaluar_nodo(self,node):

    if (node is None): # si es nulo devolvemos nulo
      return None

    # creamos estas variables para que no se tenga que estar llamando todo el rato
    derecha = node.nodo_derecha

    izquierda = node.nodo_izquierda
    
    central = node.nodo_central

    # este if es para el caso en el que tenemos el final de una rama del árbol

    if ( derecha is None and izquierda is None):

      return central

    # si es un operador evaluamos la izquierda y la derecha en la función

    right = self.evaluar_nodo(derecha)
    
    left = self.evaluar_nodo(izquierda)

    # ahora que sabemos que tenemos un operador calculamos la operación, tenemos que separar el caso de ¬ de los demás
    if (central.operador == "¬"):

      operation = Operacion(right, central, None)
      
      # Si hay un operador atrapado en la rama izquierda debido al slicing, lo ejecutamos sobre el resultado
      if (left != None and hasattr(left, 'operador') == True and left.operador == "¬"):
        
        result_intermedio = operation.Resultado()
        
        p_intermedia = Proposicion(result_intermedio)
        
        operation = Operacion(p_intermedia, left, None)
    else:

      operation = Operacion(left, central, right)

    result = operation.Resultado()

    # tenemos que poner el resultado dentro de una nueva proposición
    
    return Proposicion(result) # devolvemos la proposicion










  def evaluar(self): # función que evalúa la expresión después de haber comprobado que la sintaxis es correcta

    value = self.check()

    if (value == 0):
      raise Exception("Se ha introducido una expresion erronea")
    
    else:

      ast = AST(None)
      tree = ast.crear_ast(self.array, "operador", "parentesis")

      # comenzaremos evaluando solo la ¬ porque tiene más precedencia que las otras expresiones

      simplificador = SimplificadorArbol()
      
      tree = simplificador.simplificar_general(tree)

      result = self.evaluar_nodo(tree)

      return result.value # devolvemos el resultado
