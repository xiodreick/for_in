for i in range (1,5):
    asis=0
    for j in range (1,7):
        print(f"ingrese asistenicia del estudiante",{j})
        bi=int(input("ingrese 1 si esta o 0 si no tiene asistencia"))
        if bi > 1 or bi <0:
            print("no esta dentro del rango asignado")

        