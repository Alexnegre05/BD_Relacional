
def revisar_iguales(conjunto1, conjunto2):

    if (len(conjunto1) != len(conjunto2)):

        return 0

    else:

        for elem in conjunto1.elementos:

            if elem not in conjunto2.elementos:

                return 0
            
        return 1


