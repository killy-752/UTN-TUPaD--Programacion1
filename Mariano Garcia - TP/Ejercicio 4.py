energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
nombre=""
menu_principal="1. Forzar cerradura (-20 energia, -2 tiempo). \n" \
"2. Hackear panel (-10 energia, -3 tiempo). \n" \
"3. Descansa (+15 energia, -1 tiempo, -10 energia si la alarma está encendida)."
force_try=0
mensaje_de_exito="¡Ha abierto una cerradura!"
lost=False

while nombre=="":
    nombre=input("Ingrese su nombre:")
    if nombre.isalpha():
        break
    else:
        print("Ingrese un nombre válido conformado sólo por letras.")
        nombre=""
        continue

 
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not lost:

    print(f"Le queda {energia} de energia y {tiempo} minutos. \n")

    while True:
        choice=input(menu_principal)
        if choice.isdigit():
            choice=int(choice)
            if choice > 0 and choice <=3:
                break
        else:
            print("Elija una opción válida.")
            continue

    if choice==1: #Forzar

        energia-=20
        tiempo-=2
        force_try+=1

        if force_try >= 3:
            alarma=True
            force_try=0
            print("\n La cerradura se trabó. ¡Ha activado la alarma! \n")
            lost=True

        elif energia < 40:
            while True:
                lock=input("Elija un número del 1 al 3 para forzar la cerradura.")
                if lock.isdigit():
                    lock=int(lock)
                    if lock > 0 and lock <=3:
                        if lock == 3:
                            if alarma:
                                print("¡La alarma está sonando, forzar la cerradura falló! \n")
                            else:    
                                alarma=True
                                print("¡Ha activado la alarma!")
                            
                            break
                        else:
                            cerraduras_abiertas+=1
                            print(mensaje_de_exito)
                            print(f"Ha abierto {cerraduras_abiertas} cerraduras.")
                            break
                else:
                    print("Opción inválida, ingrese un número del 1 al 3.")
                    break
        else:
            if not alarma:
                cerraduras_abiertas += 1
                print(mensaje_de_exito)
                print(f"Ha abierto {cerraduras_abiertas} cerraduras. \n")
            if alarma:
                print("¡Imposible abrir la cerradura mientras suena la alarma! \n")


    if choice == 2: #Hackear panel
        force_try=0
        energia-=10
        tiempo-=3
        for i in range(4):
            codigo_parcial+="@"
            print(codigo_parcial)
        if len(codigo_parcial) >= 8:
            cerraduras_abiertas += 1
            print(mensaje_de_exito)
            print(f"Ha abierto {cerraduras_abiertas} cerraduras. \n")

    if choice == 3: #Descanso
        force_try=0
        energia+=15
        tiempo-=1

        if alarma:
            energia-=10
            
        if energia>100:
            energia=100

    if alarma and tiempo < 3 and cerraduras_abiertas > 0:
        print("\n ¡Alarma sonando! ¡Tiempo insuficiente! ¡¡SISTEMA BLOQUEADO!!")
        lost=True
        break

    if energia <=0 and tiempo <=0:
        lost=True
        break

if lost:
    print("¡PERDISTE EL JUEGO!")
elif cerraduras_abiertas == 3:
    print("¡GANASTE EL JUEGO!")


    

        
        
        
    
        



