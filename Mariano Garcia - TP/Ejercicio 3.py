lunes1=""
lunes2=""
lunes3=""
lunes4=""
martes1=""
martes2=""
martes3=""


valid_username = False
while not valid_username:
    username = input("Bienvenido. Ingrese su nombre:")
    if username.isalpha():
        valid_username = True
    else:
        print("Ingrese un nombre válido (Solo incluyendo caracteres alfabéticos).")

menu_list="1. Reservar turno. \n" \
"2. Cancelar turno (por nombre). \n" \
"3. Ver agenda del día. \n" \
"4. Ver resumen general. \n" \
"5. Cerrar sistema. \n" 

selected_day = 0 # Range is 1-2. 1 (Lunes), 2 (Martes)
selected_turn = 0 # Range is 1-4

def day_check(day):

    if day.isdigit():
        day = int(day)
        if day == 1 or day == 2:
            if int(day) == 1:
                day = "Lunes"
            else:
                day = "Martes"
            return day
        else:
            return False
    else:
        return False


while True:
    valid_choice = False
    print("- Bienvenido al menú principal - Elija su operación.")


    while not valid_choice:
        choice = input(menu_list)
        if choice.isdigit():
            if int(choice) >= 1 and int(choice) <=5:
                valid_choice = True
                choice = int(choice)
                break
            else:
                continue

    
    #Reservas
    if choice == 1: #Reservas

    
        while True:

            selecting_day=True
            free_day=True
            exit=False

            while True:
            
                selected_day = input("Elija el día de atención. Ingrese '1' para Lunes y '2' para Martes. \n")
                selected_day = day_check(selected_day)
                if selected_day:
                    print("Ha seleccionado el día ", selected_day, ".") 
                    break
                else:
                    print("[X] Ingrese un valor válido. '1' para Lunes y '2' para Martes.")
                    continue

            while True:
                patient_name = input("Ingrese el nombre del paciente.")
                if patient_name.isalpha():
                    break
                else:
                    print("[X] Nombre inválido. Ingrese un nombre conformado por caractéres alfabéticos.")
                    continue

            while selecting_day:

                if selected_day=="Lunes":
                    if patient_name != lunes1 and patient_name != lunes2 and patient_name != lunes3 and patient_name != lunes4:
                        if not lunes1:
                            lunes1=patient_name
                            selecting_day=False
                        elif not lunes2:
                            lunes2=patient_name
                            selecting_day=False
                        elif not lunes3:
                            lunes3=patient_name
                            selecting_day=False
                        elif not lunes4:
                            lunes4=patient_name
                            selecting_day=False
                        else:
                            print("[X] El día está lleno, por favor elija otro. \n")
                            selecting_day=False
                            free_day = False
                    else:
                        print("[X] El paciente ya está anotado ese día. Elija turno para otro paciente o cancele el turno.")
                        exit=True
                        selecting_day=False

                if selected_day=="Martes":
                    if patient_name != martes1 and patient_name != martes2 and patient_name != martes3:
                        if not martes1:
                            martes1=patient_name
                            selecting_day=False
                        elif not martes2:
                            martes2=patient_name
                            selecting_day=False
                        elif not martes3:
                            martes3=patient_name
                            selecting_day=False
                        else:
                            print("[X] El día está lleno, por favor elija otro. \n")
                            selecting_day=False
                            free_day = False
                    else:
                        print("[X] El paciente ya está anotado ese día. Elija turno para otro paciente o cancele el turno.")
                        exit=True
                        selecting_day=False

            if free_day and not exit:
                print(f"--- Turno de {patient_name} reservado correctamente. ---")

            if free_day==False:
                continue
            else:
                break

        if exit:
            break
        else:
            continue

    if choice == 2: #Cancelacion
        selecting=True
        exit=False
        while selecting:
                    
            selected_day = input("Elija el día en el cual cancelar su turno ('1' Para Lunes, '2' para Martes).")
            selected_day = day_check(selected_day)
            if selected_day:
                while True:
                    print("Ha seleccionado el día ", selected_day, ".") 

                    while True:

                        if selected_day == "Lunes" or selected_day == "Martes":
                            patient_name=input("Escriba el nombre del paciente cuyo turno quiere cancelar.")
                            if patient_name.isalpha():
                                break
                            else:
                                print("[X] Nombre inválido. Ingrese un nombre conformado por caractéres alfabéticos.")
                                continue

                    if selected_day == "Lunes":
                        if patient_name == lunes1:
                            lunes1=""
                        elif patient_name == lunes2:
                            lunes2=""
                        elif patient_name == lunes3:
                            lunes3=""
                        elif patient_name == lunes4:
                            lunes4=""
                        else:
                            selecting=False
                            print(f"[X] No existe turno para tal persona en el día {selected_day}")

                        if selecting:
                            print("\n Turno eliminado con éxito. \n")
                            selecting=False
                            exit=True
                        else:
                            exit=True
                            print("Vuelva a intentarlo.")

                    if selected_day == "Martes":
                        if patient_name == martes1:
                            lunes1=""
                        elif patient_name == martes2:
                            lunes2=""
                        elif patient_name == martes3:
                            lunes3=""
                        else:
                            selecting=False
                            print(f"No existe turno para tal persona en el día {selected_day}")

                        if selecting:
                            print("\n Turno eliminado con éxito. \n")
                            selecting=False
                            exit=True
                        else:
                            exit=True
                            print("Vuelva a intentarlo.")

                    if exit:
                        break
            else:
                print("[X] Ingrese un valor válido. '1' para Lunes y '2' para Martes.")
                break

    if choice == 3: #Agenda

        if not lunes1:
            lunes1="Libre"
        if not lunes2:
            lunes2="Libre"
        if not lunes3:
            lunes3="Libre"
        if not lunes4:
            lunes4="Libre"

        if not martes1:
            martes1="Libre"
        if not martes2:
            martes2="Libre"
        if not martes3:
            martes3="Libre"

        print("La agenda es la siguiente: \n")
        print("---Día Lunes---")
        print("Turno 1: ", lunes1)
        print("Turno 2: ", lunes2)
        print("Turno 3: ", lunes3)
        print("Turno 4: ", lunes4, "\n")

        print("---Día Martes---")
        print("Turno 1: ", martes1)
        print("Turno 2: ", martes2)
        print("Turno 3: ", martes3, "\n")

    if choice == 4: # Resumen general

        lunes_turnos=0
        martes_turnos=0

        print("--- Resumen General --- \n")
        

        if lunes1:
            lunes_turnos+=1
        if lunes2:
            lunes_turnos+=1
        if lunes3:
            lunes_turnos+=1
        if lunes4:
            lunes_turnos+=1

        if martes1:
            martes_turnos+=1
        if martes2:
            martes_turnos+=1
        if martes3:
            martes_turnos+=1

        lunes_libres=4-(lunes_turnos)
        martes_libres=3-(martes_turnos)

        print("    Día Lunes: \n")
        print(f"El día Lunes tiene {lunes_libres} turnos libres y {lunes_turnos} ocupados.")
        print("    Día martes: \n")
        print(f"El día martes tiene {martes_libres} turnos libres y {martes_turnos} ocupados.")

        if lunes_libres > martes_libres:
            print("El día Lunes tiene más turnos disponibles.")
        elif martes_libres > lunes_libres:
            print("El día Martes tiene más turnos disponibles.")
        elif lunes_libres == martes_libres:
            print("Ambos días tienen la misma cantidad de turnos disponibles.")

    if choice == 5:
        print("¡Hasta la próxima!")
        break
                