import getpass
RESET="\033[0m"; BOLD="\033[1m"
CYAN="\033[36m"; GREEN="\033[32m"; YELLOW="\033[33m"
LINEA = CYAN + "─"*56 + RESET

print(LINEA)
print("---JUEGO DE PIEDRA, PAPEL O TIJERAS---")
print(LINEA)
print()
print("--REGLAS DEL JUEGO--")

x = input("¿Te sabes como se juega piedra papel o tijeras? (s/n)")

if x == "s": 
    print(GREEN, end=""); print("¡Perfecto! sigamos con las otras reglas"); print(RESET, end="")
    
elif x == "n":
    print("Bien estas son las reglas de PIEDRA PAPEL O TIJERAS")
    print("""
Piedra🪨 vence a Tijera✂️.
Tijera✂️ vence a Papel📄.
Papel📄 vence a Piedra🪨.
Si ambos jugadores eligen la misma opción, es un empate.
Este juego solo se puede jugar de a dos.
        """)
    
else:
    print(YELLOW, end=""); print("No se entendio lo ingresado, asi que se asumira que si sabe jugar"); print(RESET, end=""
    
print()

print("--REGLAS DEL PROGRAMA--")
print("""
Ingresando los numeros salen los siguientes acciones:
1: Piedra \n2: Papel\n3: Tijera

No se puede ingresar otros valores que no sean 1, 2 o 3
Pero para salir se tiene que terminar una ronda y escribir "n"
En caso de querer seguir jugando ingresar "s"

En caso de que se continue se va a generar un puntaje para ver que jugador gano mas veces
y al salir se muestra el resultado.
      """)

print(BOLD + "--¡Que empiece el juego!--" + RESET)
print(LINEA)
print()

def juego_con_persona():
    empate = 0
    victorias_de_jugador1 = 0
    victorias_de_jugador2 = 0

    while True:
        print(LINEA)
        print(BOLD, end=""); print("Turno del jugador 1"); print(RESET, end="")
        ManoJugador1 = getpass.getpass("Ingresa:\n1 para Piedra🪨\n2 para Papel📄\n3 para Tijera✂️\n(Oculto): ")
        while ManoJugador1 not in ("1","2","3"):
            print(YELLOW, end=""); print("❌ Entrada inválida. Solo 1, 2 o 3."); print(RESET, end="")
            ManoJugador1 = getpass.getpass("Vuelve a intentar (oculto): ")
        ManoJugador1 = int(ManoJugador1)

        print()
        print(BOLD, end=""); print("Turno del jugador 2"); print(RESET, end="")
        ManoJugador2 = getpass.getpass("Ingresa:\n1 para Piedra🪨\n2 para Papel📄\n3 para Tijera✂️\n(Oculto): ")
        while ManoJugador2 not in ("1","2","3"):
            print(YELLOW, end=""); print("❌ Entrada inválida. Solo 1, 2 o 3."); print(RESET, end="")
            ManoJugador2 = getpass.getpass("Vuelve a intentar (oculto): ")
        ManoJugador2 = int(ManoJugador2)
        print()

        if ManoJugador1 == ManoJugador2:
            print(YELLOW, end=""); print("Empate"); print(RESET, end="")
            empate +=1
        elif (ManoJugador1 == 1 and ManoJugador2 == 3) or \
             (ManoJugador1 == 3 and ManoJugador2 == 2) or \
             (ManoJugador1 == 2 and ManoJugador2 == 1):
            print(GREEN, end=""); print("Gana Jugador 1"); print(RESET, end="")
            victorias_de_jugador1 += 1
        else:
            print(GREEN, end=""); print("Gana jugador 2"); print(RESET, end="")
            victorias_de_jugador2 += 1

        print()
        x3 = input("¿Quieres continuar? (s/n) ").strip().lower()
        if x3 == "n":
            print(LINEA)
            print("--Fin del juego--")
            print("Victorias del jugador 1:", victorias_de_jugador1)
            print("Victorias del jugador 2:", victorias_de_jugador2)
            print("Empates:", empate)
            print(LINEA)
            break
        elif x3 == "s":
            print("--Nueva ronda--")
            print()

def main():
    eleccion = input("¿Quieres jugar contra otra persona? (s/n): ").strip().lower()
    if eleccion == "s": juego_con_persona()
    elif eleccion == "n": print("Por ahora solo se puede jugar contra otra persona. ¡Vuelve pronto!")
    else:
        print(YELLOW, end=""); print("Porfavor ingresa s o n"); print(RESET, end="")
        main()

if __name__ == "__main__":
    main()