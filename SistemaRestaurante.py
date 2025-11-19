class Empleado:
    def __init__(self, id, nombre, cargo):
        self.id = id
        self.nombre = nombre
        self.cargo = cargo

class Turno:
    def __init__(self, id, id_empleado, fecha_inicio, fecha_fin):
        self.id = id
        self.id_empleado = id_empleado
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin

class SistemaRestaurante:
    def __init__(self):
        self.empleados = []
        self.turnos = []

    def agregar_empleado(self, empleado):
        self.empleados.append(empleado)

    def asignar_turno(self, id_empleado, fecha_inicio, fecha_fin):
        nuevo_turno = Turno(len(self.turnos) + 1, id_empleado, fecha_inicio, fecha_fin)
        self.turnos.append(nuevo_turno)
        return nuevo_turno

def listar_empleados_con_turnos(sistema):
    for empleado in sistema.empleados:
        turnos_empleado = [turno for turno in sistema.turnos if turno.id_empleado == empleado.id]
        print(f'Empleado: {empleado.nombre}, Cargo: {empleado.cargo}, Turnos: {len(turnos_empleado)}')

def buscar_empleado_y_mostrar_turno(sistema, id_empleado):
    empleado_encontrado = next((e for e in sistema.empleados if e.id == id_empleado), None)
    if empleado_encontrado:
        print(f'Empleado: {empleado_encontrado.nombre}, Cargo: {empleado_encontrado.cargo}')
        turnos_empleado = [turno for turno in sistema.turnos if turno.id_empleado == id_empleado]
        for turno in turnos_empleado:
            print(f'Turno: {turno.id}, Desde: {turno.fecha_inicio}, Hasta: {turno.fecha_fin}')
    else:
        print("Empleado no encontrado.")
sistema = SistemaRestaurante()
sistema.agregar_empleado(Empleado(1, 'Juan Perez', 'Cocinero'))
sistema.agregar_empleado(Empleado(2, 'Ana Gomez', 'Mesera'))
sistema.asignar_turno(1, '2023-11-20 08:00', '2023-11-20 16:00')
sistema.asignar_turno(2, '2023-11-20 16:00', '2023-11-20 00:00')
listar_empleados_con_turnos(sistema)
buscar_empleado_y_mostrar_turno(sistema, 1)