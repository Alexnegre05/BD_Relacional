from Conjuntos.modelos import Comparadores, Conjunto, Conjunto_General, Operador, Pertenencia

from Conjuntos.conjuntos_iguales_nulos import revisar_iguales

from mi_ast import AST

class SimplificadorArbol:

    __slots__ = ()
    
    def __init__(self):
        pass

    

    def simplificar_union(self, nodo_actual):

        nodo_izq = nodo_actual.nodo_izquierda

        nodo_der = nodo_actual.nodo_derecha


        izq_es_conjunto = (nodo_izq is not None and isinstance(nodo_izq.nodo_central, Conjunto) == True)

        der_es_conjunto = (nodo_der is not None and isinstance(nodo_der.nodo_central, Conjunto) == True)

        # casos donde almenos uno de los dos conjuntos es el vacio
        if (izq_es_conjunto == True and len(nodo_izq.nodo_central) == 0):

             return nodo_der

        elif (der_es_conjunto == True and len(nodo_der.nodo_central) == 0):

             return nodo_izq

        # caso donde tenemos A union A



        if (izq_es_conjunto == True): # si es un conjunto

             if (der_es_conjunto == True):

                if revisar_iguales(nodo_izq.nodo_central, nodo_der.nodo_central) == 1:
                                
                    return nodo_izq

        return nodo_actual # en caso de no simplificar nada







    def simplificar_interseccion(self, nodo_actual):
    
            nodo_izq = nodo_actual.nodo_izquierda
    
            nodo_der = nodo_actual.nodo_derecha


            izq_es_conjunto = (nodo_izq is not None and isinstance(nodo_izq.nodo_central, Conjunto) == True)

            der_es_conjunto = (nodo_der is not None and isinstance(nodo_der.nodo_central, Conjunto) == True)
    
            # casos donde almenos uno de los dos conjuntos es el vacio
            if (izq_es_conjunto == True and len(nodo_izq.nodo_central) == 0):
    
                 return nodo_izq
    
            elif (der_es_conjunto == True and len(nodo_der.nodo_central) == 0):
    
                 return nodo_der


    
            # caso donde tenemos A interseccion A
            
            if (izq_es_conjunto == True): # si es un conjunto
    
                 if (der_es_conjunto == True):
    
                    if revisar_iguales(nodo_izq.nodo_central, nodo_der.nodo_central) == 1:
                                    
                        return nodo_izq
    
            return nodo_actual # en caso de no simplificar nada 




    def simplificar_diferencia(self, nodo_actual):

        nodo_izq = nodo_actual.nodo_izquierda

        nodo_der = nodo_actual.nodo_derecha

        izq_es_conjunto = (nodo_izq is not None and isinstance(nodo_izq.nodo_central, Conjunto) == True)
        
        der_es_conjunto = (nodo_der is not None and isinstance(nodo_der.nodo_central, Conjunto) == True)
        
        # si tenemos  Ø - B = Ø (si el de la izquierda es vacío, el resultado es vacío)
        if (izq_es_conjunto == True and len(nodo_izq.nodo_central) == 0):
            
            return nodo_izq

        # si tenemos A - Ø = A (si el de la derecha es vacío, devolvemos A)
        elif (der_es_conjunto == True and len(nodo_der.nodo_central) == 0):
            
            return nodo_izq



        if (izq_es_conjunto == True): # caso A - A = Ø 
            
            if (der_es_conjunto == True):

                if revisar_iguales(nodo_izq.nodo_central, nodo_der.nodo_central) == 1:

                    conjunto_vacio = Conjunto("vacio", [])

                    return AST(conjunto_vacio) # hay que crear un nuevo nodo que sea un conjunto vacio como nodo de el ast


        return nodo_actual




    def simplificar_diferencia_simetrica(self, nodo_actual):

        nodo_izq = nodo_actual.nodo_izquierda

        nodo_der = nodo_actual.nodo_derecha

        izq_es_conjunto = (nodo_izq is not None and isinstance(nodo_izq.nodo_central, Conjunto) == True)
                
        der_es_conjunto = (nodo_der is not None and isinstance(nodo_der.nodo_central, Conjunto) == True)
        
        # si tenemos Ø Δ A = A
        if (izq_es_conjunto == True and len(nodo_izq.nodo_central) == 0):
            
            return nodo_der

        # 2. Caso A Δ Ø = A
        elif (der_es_conjunto == True and len(nodo_der.nodo_central) == 0):
            
            return nodo_izq

        # 3. Caso A Δ A = Ø

        if (izq_es_conjunto == True):

            if (der_es_conjunto == True):

                if revisar_iguales(nodo_izq.nodo_central, nodo_der.nodo_central) == 1:

                    return AST(Conjunto("vacio", []))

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
                
                print(numero_actual_nodos)
                print(numero_nodos)
                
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

            elif (operador == "∩"):

                 arbol = self.simplificar_interseccion(arbol)

            elif (operador == "-"):

                 arbol = self.simplificar_diferencia(arbol)

            elif (operador == "Δ"):

                arbol = self.simplificar_diferencia_simetrica(arbol)

            return arbol