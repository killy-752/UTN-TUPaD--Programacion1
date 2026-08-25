'Credenciales'
usuario_valido = 'alumno'
input_usuario = ''
pass_valido = 'python123'
input_pass = ''
pass_changing=False
intentos_max = 3
intentos = intentos_max
cuenta_bloqueada = False
acceso_menu = False
eleccion=int

while intentos > 0 and not cuenta_bloqueada:

    input_usuario = input("Ingrese su nombre de usuario: ")
    input_pass = input("Ingrese su contraseña: ")

    if input_usuario == usuario_valido and input_pass == pass_valido:
        print("[!] ¡Ingreso correcto! ")
        acceso_menu = True
        break
    else:
        print("[!] Ingreso incorrecto. Intente nuevamente (Solo cuenta con 3 intentos).")
        intentos -= 1
        if intentos == 0:
                print("[!] SU CUENTA HA SIDO BLOQUEADA [!]")
                cuenta_bloqueada = True
                break
        continue

    

while acceso_menu:
    eleccion=input("<---- MENÚ PRINCIPAL ----> \n Elija una opción: \n 1. Ver estado de inscripción. \n 2. Cambiar clave. \n 3. Mostrar mensaje motivacional. \n 4. Salir. \n")
 
    if  eleccion.isdigit():
        eleccion=int(eleccion)
    else:
        print("[!] Elija un número válido del 1 al 4. \n")
        continue

    if eleccion > 0 and eleccion <= 4:
    
        if eleccion == 1:
            print("[>] Estado de inscripción: INSCRIPTO \n")

        if eleccion == 2:
            pass_changing=True
            while pass_changing:
                print("[>] Cambio de clave - ")
                input_pass =  input("Ingrese su nueva clave: ")
                if len(input_pass) >= 6:
                    new_pass = input("Confirme su nueva contraseña:")
                    if input_pass == new_pass:
                        pass_valido = new_pass
                        print("[!] ¡Contraseña cambiada con éxito! \n")
                        pass_changing = False
                    else:
                        print("[!] Sus dos claves no coinciden, intente nuevamente.\n")
                        continue
                else:
                    print("Su nueva clave debe tener al menos 6 (seis) caracteres." \
                    " Intente nuevamente. \n")
                    continue

        if eleccion == 3:
            print("------")
            print("\n 'No te des por vencido, \n" \
            "Ni aun vencido. \n" \
            "No te sientas esclavo, \n" \
            "Ni aun esclavo. \n" \
            "Trémulo de pavor, piénsate bravo. \n'")
            print("------")

        if eleccion == 4:
            acceso_menu=False

    else:
        print("[!] Elija un número válido del 1 al 4.")
        continue