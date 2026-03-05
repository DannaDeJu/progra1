class Persona():
    def __init__(self,idPersona,nombre,email,telefono):
        self.id = idPersona
        self.nom = nombre
        self.eml = email
        self.tel = telefono

    def login(self):
        print(f"\nIniciaste sesión {self.nom}")

    def logout(self):
        print(f"Cerraste sesión {self.nom}")

    def Ac_dts(self,email,telefono):
        self.eml = email
        self.tel = telefono
        print("Datos actualizados.")

    def Ver_dts(self):
        print("\nID:",self.id)
        print("Nombre:",self.nom)
        print("Email:",self.eml)
        print("Teléfono:",self.tel)

class Promocion():
    def __init__(self,codigo,descripcion,porcentaje_descuento,fecha_expiracion):
        self.cod = codigo
        self.desc = descripcion
        self.pord = porcentaje_descuento
        self.fchex = fecha_expiracion

class Usuario(Persona):
    def __init__(self,id,nombre,email,telefono):
        super().__init__(id,nombre,email,telefono)
        self.his_rs = []
        self.carrito = []
        self.promos_disponibles = []

    def reservas_activas(self):
        return [r for r in self.his_rs if r.est == "Pendiente"]

    def crear_reserva(self,funcion,asientos):
        total = funcion.pb * len(asientos)
        if self.promos_disponibles:
            print("\n| ----- Promociones ----- |")
            for i,p in enumerate(self.promos_disponibles):
                print(i+1,"-",p.desc,"(",p.pord,"%)")
            print("0 - No usar")

            op = int(input("Selecciona promoción: "))
            if op != 0 and 1 <= op <= len(self.promos_disponibles):
                promo = self.promos_disponibles.pop(op-1)
                descuento = total * (promo.pord/100)
                total -= descuento
                print("Promoción aplicada.")

        r = Reserva(len(self.his_rs)+1,self,funcion,asientos,total,"Pendiente")
        self.his_rs.append(r)
        funcion.asientos_ocupados += asientos
        print("Reserva agregada.")
    def agregar_producto(self,producto,cantidad):
        total = producto.prc * cantidad
        self.carrito.append((producto,cantidad,total))
        print("Producto agregado.")

    def cancelar_reserva(self):
        activas = self.reservas_activas()
        if not activas:
            print("No tienes reservas activas.")
            return
        print("\n| ----- Reservas Activas ----- |")

        for r in activas:
            print("ID:",r.idres,"Película:",r.fun.pelicula.titulo,"Asientos:",r.asi)
        idr = int(input("ID a cancelar (0 cancelar): "))
        if idr == 0:
            return
        for r in activas:
            if r.idres == idr:
                r.est = "Cancelada"
                for a in r.asi:
                    if a in r.fun.asientos_ocupados:
                        r.fun.asientos_ocupados.remove(a)
                print("Reserva cancelada.")
                return
        print("ID inválido.")

    def cancelar_todo_si_sale(self):
        for r in self.reservas_activas():
            for a in r.asi:
                if a in r.fun.asientos_ocupados:
                    r.fun.asientos_ocupados.remove(a)
            r.est = "Cancelada"
        self.carrito.clear()
    def pagar(self):
        activas = self.reservas_activas()
        if not activas and not self.carrito:
            print("No hay reservas activas.")
            return

        total = 0
        print("\n| ----- Detalle de Pago ----- |")
        for r in activas:
            print("Reserva:",r.fun.pelicula.titulo,"Asientos:",r.asi,"Total:",r.mont)
            total += r.mont
        for p,c,t in self.carrito:
            print("Producto:",p.nom,"x",c,"Total:",t)
            total += t
        print("TOTAL:",total)
        op = input("¿Confirmar pago? (1=Sí / 0=Cancelar): ")
        if op != "1":
            print("Pago cancelado.")
            return

        for r in activas:
            r.confirmar_pago()
        print("\n| ----- Ticket ----- |")
        for r in activas:
            r.ticket()
        for p,c,t in self.carrito:
            print("Producto:",p.nom,"x",c,"Total:",t)
        print("Total Pagado:",total)
        print("| ---------------------------- |")
        self.carrito.clear()

class Empleado(Persona):
    def __init__(self,id,nombre,email,telefono,rol):
        super().__init__(id,nombre,email,telefono)
        self.rol = rol
        self.entrada = False

    def marcar_entrada(self):
        self.entrada = True
        print("Entrada marcada.")

class Sala():
    def __init__(self,id_sala,nombre,tipo,capacidad,vip):
        self.id = id_sala
        self.nombre = nombre
        self.tipo = tipo
        self.capacidad = capacidad
        self.vip = vip

class Pelicula():
    def __init__(self,titulo,clasificacion):
        self.titulo = titulo
        self.clasificacion = clasificacion

    def EsAptaParaTodoPublico(self):
        return self.clasificacion == "A"

class Funcion():
    def __init__(self,id_funcion,pelicula,sala,horario,precio):
        self.id = id_funcion
        self.pelicula = pelicula
        self.sala = sala
        self.horario = horario
        self.pb = precio
        self.asientos_ocupados = []

    def asientos_disponibles(self):

        todos = list(range(1,self.sala.capacidad+1))

        return [a for a in todos if a not in self.asientos_ocupados]

class Producto():
    def __init__(self,id_producto,nombre,precio):

        self.id = id_producto
        self.nom = nombre
        self.prc = precio

class Reserva():
    def __init__(self,id_reserva,usuario,funcion,asientos,monto,estado):

        self.idres = id_reserva
        self.us = usuario
        self.fun = funcion
        self.asi = asientos
        self.mont = monto
        self.est = estado

    def confirmar_pago(self):

        self.est = "Pagada"

    def ticket(self):

        print("Película:",self.fun.pelicula.titulo)

        print("Sala:",self.fun.sala.nombre,"VIP:",self.fun.sala.vip)

        print("Asientos:",self.asi)

        print("Total:",self.mont)


