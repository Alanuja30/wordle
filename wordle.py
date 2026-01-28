print ('Bievenido al Juego de Wordle')

clave = 'Fuerza'
intentos = 6
letra_verificadas = []
cantidad_letras = 5

ingresado = input('Ingrese palabra de 5 letras:')

#Recorrer palabra
def verificador(ingresada, secreta)
    for letra in range(cantidad_letras):
        palabras_iguales = ingresada[letra] == clave[letra] #TRUE
        letra_existe = ingresada[letra] in clave

        #Si las letras son iguales
        if palabras_iguales:
            letra_verificadas.append(f'[{ingresada[letra]}]')
        elif letra_existe:
            letra_verificadas.append(f'({ingresada[letra]})')
        else:
    return  letra_verificadas