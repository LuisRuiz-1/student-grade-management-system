MATERIAS = ("Física", "Cálculo", "Programación", "Química")
alumnos = {}
promedios = []

def promedio(calificaciones):
    suma = 0
    for num in calificaciones:
        suma += num
    promedio = suma / 4
    promedios.append(promedio)
    return promedio

def agregar_alumno():
    x = input("Cual es el nombre del alumno: ")
    if x in alumnos:
        print("Este alumno ya existe")
        return
    else:
        alumnos[x] = 0
        calif = []
        print("Escribe tu calificación en orden (Física, Cálculo, Programación, Química).")
        while len(calif) != 4:
            y = float(input("Escribe tu calificacion: "))
            if 0 <= y <= 100:
                calif.append(y)
            else:
                print("Calificacion no valida")
        calif = tuple(calif)
        alumnos[x] = calif
        promedio(calif)
        return 

def listar_alumno():
    i = 0
    for nombre, valores in alumnos.items():
        i += 1
        print(f"{i}.- {nombre} {valores} promedio {promedios[i - 1]}")
    return

def boleta_de_un_alumno(x):
    if x in alumnos:
        a = 0
        for i in range(len(MATERIAS)):
            print(f"{MATERIAS[i]}: {alumnos[x][i]}")
        for alumno in alumnos:
            if alumno == x:
                y = a
                break
            else:
                a += 1
        if promedios[y] >= 70:
            print(f"Promedio: {promedios[y]} (aprobado)")
        else:
            print(f"Promedio: {promedios[y]} (reprobado)")
        return
    else:
        print(f"-1 (No existe)")
        return -1
    
def promedio_del_grupo():
    suma = 0
    for num in promedios:
        suma += num
    promedio = suma / len(promedios)
    print(f"Promedio del grupo: {promedio}")
    return promedio

def mejor_promedio():
    mayor = 0
    for i in range(len(promedios)):
        if promedios[i] > mayor:
            mayor = promedios[i]
    x = promedios.index(mayor)
    num = 0
    for nombre, valores in alumnos.items():
        if num == x:
            persona = nombre
            break
        else:
            num += 1
    print(f"{persona} con {mayor}")
    
def aprobados_reprobados():
    aprobados = []
    alumnos1 = []
    promedios1 = []
    for nombre1, valores in alumnos.items():
        alumnos1.append(nombre1)
    for promedio in promedios:
        promedios1.append(promedio)
    cantidad1 = 0
    for num in promedios:
        if num >= 70:
            cantidad1 += 1
            x = promedios1.index(num)
            aprobados.append(alumnos1[x])
            promedios1.remove(num)
            alumnos1.remove(alumnos1[x])
    
    reprobados = []
    alumnos2 = []
    promedios2 = []
    for nombre2, valores in alumnos.items():
        alumnos2.append(nombre2)
    for promedio in promedios:
        promedios2.append(promedio)
    cantidad2 = 0
    for num in promedios:
        if num < 70:
            cantidad2 += 1
            x = promedios2.index(num)
            reprobados.append(alumnos2[x])
            promedios2.remove(num)
            alumnos2.remove(alumnos2[x])
            
    print(f"Aprobados: {aprobados} ({cantidad1}). Reprobados: {reprobados} ({cantidad2}).")
    return aprobados, reprobados

def promedio_por_materia():
    suma_fisica = 0
    suma_calculo = 0
    suma_programacion = 0
    suma_quimica = 0
    promedio_materias = {}
    for materia in MATERIAS:
        if materia == "Física":
            for nombre, valores in alumnos.items():
                suma_fisica += alumnos[nombre][0]
        elif materia == "Cálculo":
            for nombre, valores in alumnos.items():
                suma_calculo += alumnos[nombre][1]
        elif materia == "Programación":
            for nombre, valores in alumnos.items():
                suma_programacion += alumnos[nombre][2]
        elif materia == "Química":
            for nombre, valores in alumnos.items():
                suma_quimica += alumnos[nombre][3]
    promedio_fisica = suma_fisica / len(alumnos)
    promedio_calculo = suma_calculo / len(alumnos)
    promedio_programacion = suma_programacion / len(alumnos)
    promedio_quimica = suma_quimica / len(alumnos)
    promedio_materias["Física"] = promedio_fisica
    promedio_materias["Cálculo"] = promedio_calculo
    promedio_materias["Programación"] = promedio_programacion
    promedio_materias["Química"] = promedio_quimica
    print(f"Física: {promedio_fisica}, Cálculo: {promedio_calculo}, Programación: {promedio_programacion}, Química: {promedio_quimica}")
    return promedio_materias
            

def cambiar_una_calificacion():
    x = input("Escribe tu nombre: ")
    if x in alumnos:
        y = int(input("Escribe el numero de la materia (1-4): "))
        if 1 <= y <= 4:
            z = float(input("Escribe la nueva calificacion: "))
            if 0 <= z <= 100:
                a = 0
                for nombre, valores in alumnos.items():
                    if nombre == x:
                        calif = alumnos[nombre]
                        calif = list(calif)
                        calif.insert(y - 1, z)
                        calif.pop(y)
                        calif = tuple(calif)
                        alumnos[nombre] = calif
                        suma = 0
                        for i in range(4):
                            suma += alumnos[x][i]
                        promedio = suma / 4
                        promedios.insert(a, promedio)
                        promedios.pop(a + 1)
                        break
                    else:
                        a += 1
            else:
                print("Calificación no valida")
                return
        else:
            print("Esa materia no existe")
            return
    else:
        print("Este alumno no existe")
    return

def eliminar_alumno():
    x = input("Escribe el nonbre del alumno: ")
    if x in alumnos:
        a = 0
        for nombre, valores in alumnos.items():
            if nombre == x:
                alumnos.pop(nombre)
                promedios.pop(a)
                break
            else:
                a += 1
    else:
        print("No existe")

print("Bienvenido")
while True:
    print("""Opciones:
1. Agregar alumno
2. Listar alumnos
3. Boleta de un alumno
4. Promedio del grupo
5. Mejor promedio
6. Aprobados y reprobados
7. Promedio por materia
8. Cambiar una calificacion
9. Eliminar alumno""")
    opcion = int(input("Escribe el numero de tu opcion: "))
    if opcion == -1:
        print("Gracias")
        break
    elif opcion == 1:
        agregar_alumno()
    elif opcion == 2:
        if len(alumnos) != 0:
            listar_alumno()
        else:
            print("No hay alumnos")
    elif opcion == 3:
        if len(alumnos) != 0:
            x = input("Escribe el nombre del alumno: ")
            boleta_de_un_alumno(x)
        else:
            print("No hay alumnos")
    elif opcion == 4:
        if len(alumnos) != 0:
            promedio_del_grupo()
        else:
            print("No hay alumnos")
    elif opcion == 5:
        if len(alumnos) != 0:
            mejor_promedio()
        else:
            print("No hay alumnos")
    elif opcion == 6:
        if len(alumnos) != 0:
            aprobados_reprobados()
        else:
            print("No hay alumnos")
    elif opcion == 7:
        if len(alumnos) != 0:
            promedio_por_materia()
        else:
            print("No hay alumnos")
    elif opcion == 8:
        if len(alumnos) != 0:
            cambiar_una_calificacion()
        else:
            print("No hay alumnos")
    elif opcion == 9:
        if len(alumnos) != 0:
            eliminar_alumno()
        else:
            print("No hay alumnos")
    else:
        print("Opcion no valida")