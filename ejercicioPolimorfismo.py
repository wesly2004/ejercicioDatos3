
class OperationResult:
    #Clase para manejar respuestas de operaciones
    def __init__(self, message: str, success: bool, data=None):
        self.message = message
        self.success = success
        self.data = data

    def __str__(self):
        return f"Mensaje: {self.message} | Éxito: {self.success}"


class Persona:
    #Clase base para representar una persona
    def __init__(self, nombre: str, matricula: str):
        self._nombre = nombre
        self._matricula = matricula

    def mostrar_datos(self):
        raise NotImplementedError("Este método debe ser implementado en la subclase.")


class Estudiante(Persona):
    #Clase abstracta para estudiantes
    def __init__(self, nombre: str, matricula: str):
        super().__init__(nombre, matricula)
        self._nota_examen = 0
        self._nota_practica = 0

    def set_notas(self, examen: float, practica: float):
        self._nota_examen = examen
        self._nota_practica = practica

    def get_promedio(self):
        return (self._nota_examen + self._nota_practica) / 2

    def esta_aprobado(self):
        return self.get_promedio() >= 70


class EstudiantePresencial(Estudiante):
    #Clase que representa a un estudiante presencial
    def mostrar_datos(self):
        print(f"[Presencial] {self._nombre} ({self._matricula}) - Promedio: {self.get_promedio():.2f}")


class EstudianteDistancia(Estudiante):
    #Clase que representa a un estudiante a distancia
    def mostrar_datos(self):
        print(f"[Distancia] {self._nombre} ({self._matricula}) - Promedio: {self.get_promedio():.2f}")


class Grupo:
    #Representa un grupo de estudiantes
    def __init__(self, nombre: str):
        self._nombre = nombre
        self._estudiantes = []

    def agregar_estudiante(self, estudiante: Estudiante):
        self._estudiantes.append(estudiante)
        return OperationResult("Estudiante agregado correctamente", True, estudiante)

    def registrar_notas(self, matricula: str, examen: float, practica: float):
        for e in self._estudiantes:
            if e._matricula == matricula:
                e.set_notas(examen, practica)
                return OperationResult(f"Notas registradas para {e._nombre}", True, e)
        return OperationResult("Estudiante no encontrado", False)

    def mostrar_calificaciones(self):
        print(f"\n== Calificaciones del grupo {self._nombre} ==")
        for e in self._estudiantes:
            e.mostrar_datos()

    def porcentaje_aprobados(self):
        if not self._estudiantes:
            return 0
        aprobados = len([e for e in self._estudiantes if e.esta_aprobado()])
        return (aprobados * 100) / len(self._estudiantes)


class Asignatura:
    #Representa una asignatura que contiene varios grupos
    def __init__(self, nombre: str):
        self._nombre = nombre
        self._grupos = []

    def agregar_grupo(self, grupo: Grupo):
        self._grupos.append(grupo)

    def mostrar_grupos(self):
        print(f"\n=== Asignatura: {self._nombre} ===")
        for g in self._grupos:
            g.mostrar_calificaciones()
            print(f"Porcentaje de aprobados: {g.porcentaje_aprobados():.2f}%\n")


class Docente:
    #Representa un docente con sus asignaturas
    def __init__(self, nombre: str):
        self._nombre = nombre
        self._asignaturas = []

    def agregar_asignatura(self, asignatura: Asignatura):
        self._asignaturas.append(asignatura)

    def mostrar_reporte(self):
        print(f"\n=== Reporte del Docente {self._nombre} ===")
        for a in self._asignaturas:
            a.mostrar_grupos()


# === Programa Principal ===
def main():
    print("=== Sistema de Control de Estudiantes ===")
    docente = Docente("Profesor Juan Pérez")

    nombre_asig = input("Ingrese el nombre de la asignatura: ")
    asignatura = Asignatura(nombre_asig)

    nombre_grupo = input("Ingrese el nombre del grupo: ")
    grupo = Grupo(nombre_grupo)

    try:
        n = int(input("¿Cuántos estudiantes desea agregar?: "))
    except ValueError:
        print("Error: Debe ingresar un número entero.")
        return

    for i in range(n):
        print(f"\nEstudiante #{i+1}")
        nombre = input("Nombre: ")
        matricula = input("Matrícula: ")

        tipo = input("Tipo (1-Presencial, 2-Distancia): ")
        if tipo == "1":
            estudiante = EstudiantePresencial(nombre, matricula)
        else:
            estudiante = EstudianteDistancia(nombre, matricula)

        resultado = grupo.agregar_estudiante(estudiante)
        print(resultado)

        try:
            examen = float(input("Nota examen: "))
            practica = float(input("Nota práctica: "))
        except ValueError:
            print("Error: Debe ingresar valores numéricos.")
            continue

        estudiante.set_notas(examen, practica)

    asignatura.agregar_grupo(grupo)
    docente.agregar_asignatura(asignatura)

    docente.mostrar_reporte()


if __name__ == "__main__":
    main()
