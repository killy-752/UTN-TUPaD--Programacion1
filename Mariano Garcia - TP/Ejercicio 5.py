name=""


while not name:
    name=input("Ingrese el nombre de su Gladiador:")
    if name.isalpha():
        name=name.title()
        break
    else:
        name=""
        print("Error: Solo se permiten letras.")
        continue

hp=100 # 'Hp' es Health/Hit Points.
enemy_hp=100
pociones=3
daño_base_jugador=15
daño_base_enemigo=12
turno_jugador=True
sep="\n ===== \n" # 'Sep' por separador.

while hp > 0 and enemy_hp > 0:

    print(sep)
    print("Vida restante de ",name," :", hp)
    print("Pociones restantes: ",pociones)
    print(sep)
    print("Vida restante del enemigo: ", enemy_hp)
    print(sep)

    print(sep)

    # TURNO DEL GLADIADOR

    choice=input("\n Opciones: \n" \
        "1.Ataque pesado. \n" \
        "2.Ráfaga veloz. \n" \
        "3.Curar. \n" \
            )
    if not choice.isdigit():
        print("Error: Ingrese un número válido entre 1 y 3.")
        continue
    else:
        choice=int(choice)
        if choice <0 or choice >3:
            print("Error: Ingrese un número válido entre 1 y 3.")
            continue
        else:
            if choice == 1:
                daño=0
                if enemy_hp < 20:
                    daño=(daño_base_jugador*1.5)
                else:
                    daño=daño_base_jugador

                print(f"¡{name} realiza un ataque pesado por {daño} puntos de daño!")
                enemy_hp-=daño

            if choice == 2:
                print(f"¡{name} realiza un ataque de ráfaga!")
                for i in range(3):
                    print("¡Golpe conectado por 5 de daño!")
                    enemy_hp-=5
            if choice == 3:
                if pociones >0:
                    hp+=30
                    pociones-=1
                    print(f"{name} se cura 30 puntos de vida.") #No está pedido en la consigna, pero es de sentido común agregarlo.
                    if hp > 100:
                        hp=100 #No está pedido en la consigna, pero es como usualmente funcionan estos juegos.
                else:
                    print("¡No quedan pociones!")

    #Agrego este condicional porque si el Gladiador mata
    #al enemigo antes de que pueda atacar, no debe hacerlo.
    #Si el enemigo mata al gladiador en el siguiente paso, 
    #directamente el loop no se va a seguir concretando.
    #Esto evita una condición de empate.

    if enemy_hp <=0 or hp <=0:
        break

    # TURNO DEL ENEMIGO

    print("El enemigo te atacó por 12 puntos de daño!")
    hp-=daño_base_enemigo


if hp > 0:
    print(f"¡VICTORIA! {name} ha ganado la batalla.")
else:
    print(f"XxX DERROTA XxX ¡Has caído en combate!")
