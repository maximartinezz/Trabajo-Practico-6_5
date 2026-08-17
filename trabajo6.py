# TP 6.5 - SISTEMA DE GESTIÓN DE ALUMNOS
#------------------------------------------
# CARGAR LOS DATOS DEL ARCHIVO
#"------------------------------------------"
def cargar_datos():
    alumnos = []

    try:
        archivo = open("alumnos.txt", "r")

        for linea in archivo:
            datos = linea.strip().split(";")

            if len(datos) == 8:
                alumno = {
                    "nombre": datos[0],
                    "apellido": datos[1],
                    "fecha_nacimiento": datos[2],
                    "dni": datos[3],
                    "tutor": datos[4],
                    "notas": datos[5].split(","),
                    "faltas": datos[6],
                    "amonestaciones": datos[7]
                }

                alumnos.append(alumno)

        archivo.close()

    except FileNotFoundError:
        alumnos = []

    return alumnos


# ------------------------------------------
# GUARDAR LOS DATOS EN EL ARCHIVO
# ------------------------------------------

def guardar_datos(alumnos):
    archivo = open("alumnos.txt", "w")

    for alumno in alumnos:
        notas = ",".join(alumno["notas"])

        archivo.write(
            alumno["nombre"] + ";" +
            alumno["apellido"] + ";" +
            alumno["fecha_nacimiento"] + ";" +
            alumno["dni"] + ";" +
            alumno["tutor"] + ";" +
            notas + ";" +
            alumno["faltas"] + ";" +
            alumno["amonestaciones"] + "\n"
        )

    archivo.close()


# ------------------------------------------
# MOSTRAR LOS DATOS DE UN ALUMNO
# ------------------------------------------

def mostrar_alumno(alumno):
    print("------------------------------------------")
    print("Nombre:", alumno["nombre"])
    print("Apellido:", alumno["apellido"])
    print("Fecha de nacimiento:", alumno["fecha_nacimiento"])
    print("DNI:", alumno["dni"])
    print("Tutor:", alumno["tutor"])
    print("Notas:", ", ".join(alumno["notas"]))
    print("Cantidad de faltas:", alumno["faltas"])
    print("Cantidad de amonestaciones:", alumno["amonestaciones"])
    print("------------------------------------------")


# ------------------------------------------
# MOSTRAR TODOS LOS ALUMNOS
# ------------------------------------------

def mostrar_alumnos(alumnos):

    if len(alumnos) == 0:
        print("\nNo hay alumnos registrados.")
    else:
        print("\n===== LISTA DE ALUMNOS =====")

        for alumno in alumnos:
            mostrar_alumno(alumno)


# ------------------------------------------
# AGREGAR UN ALUMNO
# ------------------------------------------

def agregar_alumno(alumnos):

    print("\n===== AGREGAR ALUMNO =====")

    nombre = input("Ingrese el nombre: ")
    apellido = input("Ingrese el apellido: ")
    fecha_nacimiento = input("Ingrese la fecha de nacimiento: ")
    dni = input("Ingrese el DNI: ")
    tutor = input("Ingrese el nombre del tutor: ")

    notas = []

    cantidad_notas = int(input("¿Cuántas notas desea ingresar?: "))

    for i in range(cantidad_notas):
        nota = input("Ingrese la nota " + str(i + 1) + ": ")
        notas.append(nota)

    faltas = input("Ingrese la cantidad de faltas: ")
    amonestaciones = input("Ingrese la cantidad de amonestaciones: ")

    alumno = {
        "nombre": nombre,
        "apellido": apellido,
        "fecha_nacimiento": fecha_nacimiento,
        "dni": dni,
        "tutor": tutor,
        "notas": notas,
        "faltas": faltas,
        "amonestaciones": amonestaciones
    }

    alumnos.append(alumno)

    guardar_datos(alumnos)

    print("\nAlumno agregado correctamente.")


# ------------------------------------------
# BUSCAR ALUMNO POR DNI
# ------------------------------------------

def buscar_alumno(alumnos, dni):

    for alumno in alumnos:
        if alumno["dni"] == dni:
            return alumno

    return None


# ------------------------------------------
# MODIFICAR UN ALUMNO
# ------------------------------------------

def modificar_alumno(alumnos):

    print("\n===== MODIFICAR ALUMNO =====")

    dni = input("Ingrese el DNI del alumno: ")

    alumno = buscar_alumno(alumnos, dni)

    if alumno is None:
        print("\nNo se encontró ningún alumno con ese DNI.")
    else:

        print("\nAlumno encontrado.")
        mostrar_alumno(alumno)

        print("\n¿Qué dato desea modificar?")
        print("1. Nombre")
        print("2. Apellido")
        print("3. Fecha de nacimiento")
        print("4. DNI")
        print("5. Tutor")
        print("6. Notas")
        print("7. Faltas")
        print("8. Amonestaciones")

        opcion = input("Ingrese una opción: ")

        if opcion == "1":
            alumno["nombre"] = input("Ingrese el nuevo nombre: ")

        elif opcion == "2":
            alumno["apellido"] = input("Ingrese el nuevo apellido: ")

        elif opcion == "3":
            alumno["fecha_nacimiento"] = input(
                "Ingrese la nueva fecha de nacimiento: "
            )

        elif opcion == "4":
            alumno["dni"] = input("Ingrese el nuevo DNI: ")

        elif opcion == "5":
            alumno["tutor"] = input("Ingrese el nuevo tutor: ")

        elif opcion == "6":
            notas = []

            cantidad_notas = int(
                input("¿Cuántas notas desea ingresar?: ")
            )

            for i in range(cantidad_notas):
                nota = input(
                    "Ingrese la nota " + str(i + 1) + ": "
                )
                notas.append(nota)

            alumno["notas"] = notas

        elif opcion == "7":
            alumno["faltas"] = input(
                "Ingrese la nueva cantidad de faltas: "
            )

        elif opcion == "8":
            alumno["amonestaciones"] = input(
                "Ingrese la nueva cantidad de amonestaciones: "
            )

        else:
            print("\nOpción incorrecta.")
            return

        guardar_datos(alumnos)

        print("\nAlumno modificado correctamente.")


# ------------------------------------------
# EXPULSAR UN ALUMNO
# ------------------------------------------

def expulsar_alumno(alumnos):

    print("\n===== EXPULSAR ALUMNO =====")

    dni = input("Ingrese el DNI del alumno: ")

    alumno = buscar_alumno(alumnos, dni)

    if alumno is None:
        print("\nNo se encontró ningún alumno con ese DNI.")
    else:

        mostrar_alumno(alumno)

        confirmar = input(
            "¿Está seguro de que desea expulsar a este alumno? (s/n): "
        )

        if confirmar.lower() == "s":

            alumnos.remove(alumno)

            guardar_datos(alumnos)

            print("\nAlumno expulsado correctamente.")

        else:
            print("\nOperación cancelada.")


# ------------------------------------------
# MENÚ PRINCIPAL
# ------------------------------------------

def menu():

    alumnos = cargar_datos()

    opcion = ""

    while opcion != "5":

        print("\n==========================================")
        print("       SISTEMA DE GESTIÓN DE ALUMNOS")
        print("==========================================")
        print("1. Mostrar alumnos")
        print("2. Agregar alumno")
        print("3. Modificar alumno")
        print("4. Expulsar alumno")
        print("5. Salir")
        print("==========================================")

        opcion = input("Ingrese una opción: ")

        if opcion == "1":
            mostrar_alumnos(alumnos)

        elif opcion == "2":
            agregar_alumno(alumnos)

        elif opcion == "3":
            modificar_alumno(alumnos)

        elif opcion == "4":
            expulsar_alumno(alumnos)

        elif opcion == "5":
            guardar_datos(alumnos)
            print("\nLos datos fueron guardados correctamente.")
            print("Programa finalizado.")

        else:
            print("\nOpción incorrecta. Intente nuevamente.")


# ------------------------------------------
# INICIO DEL PROGRAMA
# ------------------------------------------

menu()