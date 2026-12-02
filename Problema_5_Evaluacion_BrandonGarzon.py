
# Brandon Alexander Garzon Delgado
# Grupo 213022B_2204
# Programa: Ingenieria en sistemas / FUNDAMENTOS DE PROGRAMACION
# Codigo fuente: Autoria propia (Brandon Alexander Garzon Delgado)

# Registro de horas trabajadas

dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]

recursos = []

# Registro de los 4 recursos
for i in range(4):
    print("\nRegistro del recurso", i + 1)

    nombre = input("Ingrese el nombre del recurso: ").strip()

    while nombre == "":
        print("Error: El nombre no puede estar vacio.")
        nombre = input("Ingrese el nombre del recurso: ").strip()

    fila = [nombre]

    # Registro de horas por cada dia
    for dia in dias:

        while True:
            try:
                horas = float(input("Ingrese las horas trabajadas el " + dia + ": "))

                if 0 <= horas <= 24:
                    fila.append(horas)
                    break
                else:
                    print("Error: Las horas deben estar entre 0 y 24.")

            except ValueError:
                print("Error: Debe ingresar un valor numerico.")

    recursos.append(fila)


# Funcion para calcular y clasificar las horas

def calcular_horas(recursos):

    for recurso in recursos:

        nombre = recurso[0]
        total_horas = sum(recurso[1:])

        if total_horas > 40:
            jornada = "Sobretiempo"
        else:
            jornada = "Horario estandar"

        print("\nRecurso:", nombre)
        print("Total de horas:", f"{total_horas:g}")
        print("Clasificacion:", jornada)


# Mostrar resultados
calcular_horas(recursos)