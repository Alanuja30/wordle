print ('Bievenido al Juego de Wordle')

clave = 'fuerza'
intentos = 6
letra_verificadas = []
cantidad_letras = 6

ingresado = input('Ingrese palabra de 6 letras:')

#Verificar palabra
def verificador(ingresada, secreta):
    for letra in range(cantidad_letras):
        letras_iguales = ingresada[letra] == secreta[letra] #TRUE
        letra_existe = ingresada[letra] in secreta

        #Si las letras son iguales
        if letras_iguales:
            letra_verificadas.append(f'[{ingresada[letra]}]')
        elif letra_existe:
            letra_verificadas.append(f'({ingresada[letra]})')
        else:
            letra_verificadas.append(ingresada[letra])        
    return  letra_verificadas

resultado = verificador(ingresado, clave)
print(resultado)