from Conjuntos.modelos import Comparadores, Conjunto, Conjunto_General, Operador, Pertenencia

class SimplificadorArbol:
    
    def __init__(self):
        pass

    

    def simplificar_union(self, nodo_actual):

        nodo_izq = nodo_actual.nodo_izquierda

        nodo_der = nodo_actual.nodo_derecha

        if (nodo_izq is not None and (isinstance(nodo_izq.nodo_central, Conjunto) == True)): # si es un conjunto

             if (nodo_der is not None and (isinstance(nodo_der.nodo_central, Conjunto) == True)):

                  if (nodo_der.nodo_central.elementos == nodo_izq.nodo_central.elementos):

                       return nodo_actual
         

    def simplificar_general(self, arbol): # funcion que se encarga unicamente de comprovar si al llamar a las funciones que simplifican el arbol si se ha simplificado o no, si no lo ha hecho salimos
    
            if (arbol is None):

                return None
            
            cambios = True  # si es true el while continua en caso contrario el while se detiene
    
            while(cambios == True):
    
                numero_nodos = arbol.contar_nodos_ast(arbol) # esta funcion nos dice el numero de nodos de un AST
    
                    
                arbol = self.simplificar(arbol)
    
                if (arbol is None): # si el arbol es none salimos de aqui, nos ahorramos el if else
                    break
                    
                
                numero_actual_nodos = arbol.contar_nodos_ast(arbol)
                
    
                if (numero_actual_nodos == numero_nodos): # si no se ha simplificado cambios es false
    
                    cambios = False
    
              
                
            return arbol # devolvemos el arbol simplificado
    
    
    
    
    
    
    
    
    def simplificar(self, arbol): # funcion que simplifica el arbol
            
        # solo vamos a programar aquellas funciones que simplifican el arbol
    
            if (arbol == None):
                return None
    
            # primera simplificacion ¬ ¬ p == p
    
            derecha = arbol.nodo_derecha
    
            izquierda = arbol.nodo_izquierda
    
            central = arbol.nodo_central
    
    
            if (hasattr(arbol, 'nodo_derecha') and derecha != None): 
            
                arbol.nodo_derecha = self.simplificar(derecha)
            
            if (hasattr(arbol, 'nodo_izquierda') and izquierda != None): 
                    
                arbol.nodo_izquierda = self.simplificar(izquierda)
    
            # Si el nodo central no tiene un operador válido no hay nada que simplificar
            if central is None or hasattr(central, 'operador') == False:

                return arbol
    
            operador = central.operador # comprovamos antes el operador

            if (operador == "∪"):

                 arbol = self.simplificar_union(arbol)

            return arbol