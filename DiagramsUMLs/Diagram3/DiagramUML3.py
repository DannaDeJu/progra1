class Material():
    def __init__(self,id_material,titulo,año_publicacion,disponible):
        self.idm = id_material
        self.tl = titulo
        self.ap = año_publicacion
        self.dis = disponible

class Libro(Material):
    def __init__(self,id_material,titulo,año_publicacion,disponible,autor,isbn,genero):
        super(). __init__(id_material,titulo,año_publicacion,disponible)
        self.au = autor
        self.isbn = isbn
        self.gnr = genero

class Revista(Material):
    def __init__(self,id_material,titulo,año_publicacion,disponible,edicion,periodicidad):
        super(). __init__(id_material,titulo,año_publicacion,disponible)
        self.ed = edicion
        self.per = periodicidad

class MaterialDigital(Material):
    def __init__(self,id_material,titulo,año_publicacion,disponible,tipo_archivo,url_descarga,tamaño_mb):
        super(). __init__(id_material,titulo,año_publicacion,disponible)
        self.ta = tipo_archivo
        self.url = url_descarga
        self.tmb = tamaño_mb



class Persona():
    def __init__(self,id_persona,nombre,email):
        self.idp = id_persona
        self.nom = nombre
        self.eml = email

    def login(self):
        print(f"\n| --- Iniciaste sesión {self.nom} --- |")

    def Act_prf(self,nombre,email):
        self.nom = nombre
        self.eml = email
        print("\n| ----- Datos actualizados ----- |")

    def Ver_dts(self):
        print("\n| ----- Datos del Cliente ----- |")
        print("ID:",self.idp)
        print("Nombre:",self.nom)
        print("Email:",self.eml)


class Usuario(Persona):
    def __init__(self,id_persona,nombre,email,limite_prestamos):
        super(). __init__(id_persona,nombre,email)
        self.lp = limite_prestamos
        self.lsa = []

    def agr_prest(self, prest):
        if len(self.lsa) < self.lp:
            self.lsa.append(prest)
            print(f"\n| ----- Préstamo Agregado de {self.nom} ----- |")
            return True
        else:
            print("\n| ------- Límite de Préstamos Alcanzado ------- |")
            return False


class Bibliotecario(Persona):
    def __init__(self,id_persona,nombre,email):
        super(). __init__(id_persona,nombre,email)
        
    def gest_prest(self, us, prest, solicitudes):
        if not prest.mat.dis:
            print("| ----- Material NO disponible ----- |")
            prest.estado = "Rechazado"
            return
        if not us.agr_prest(prest):
            prest.estado = "Rechazado"
            return

        prest.estado = "Aprobado"
        prest.mat.dis = False
        print("| ----- Préstamo Aprobado ----- |")

        for p in solicitudes:
            if p.mat == prest.mat and p != prest:
                p.estado = "Rechazado"
        solicitudes.remove(prest)

    def tns_mat(self,mat,sucdest):
        sucdest.catloc.append(mat)
        print(f"| --- El Material {mat.tl} ha sido ransferido a {sucdest.nom} --- |")


class Sucursal():
    def __init__(self,id_sucursal,nombre):
        self.ids = id_sucursal
        self.nom = nombre
        self.catloc = []



class Prestamo():
    def __init__(self,id_prestamo,fecha_inicio,fecha_devolucion,usuario,material):
        self.idprs = id_prestamo
        self.fi = fecha_inicio
        self.fd = fecha_devolucion
        self.us = usuario
        self.mat = material
        self.pen = None
        self.estado = "Pendiente"

    def devolver(self, dias_retraso):
        if dias_retraso > 0:
            self.pen = Penalizacion(0, "Retraso en devolución", False)
            multa = self.pen.calc_mult(dias_retraso)
            print(f"Multa generada: ${multa}")
            self.pen.bloq_us(self.us)
        else:
            print("Devolución sin multa.")
        self.mat.dis = True


class Penalizacion():
    def __init__(self,monto,motivo,pagada):
        self.mont = monto
        self.moti = motivo
        self.pag = pagada   

    def calc_mult(self,diasret):
        self.mont = diasret * 10
        return self.mont

    def bloq_us(self,usuario):
        print(f"| --- El Usuario {usuario.nom}, ha sido Bloqueado por Retraso --- |")


class Catalogo():
    def __init__(self,sucursales):
        self.suc = sucursales

    def bus_au(self, autor):
        result = []
        for suc in self.suc:
            for mat in suc.catloc:
                if isinstance(mat,Libro) and mat.au == autor:
                    result.append(mat)
        return result

    def bus_suc(self,ttl):
        result = []
        for s in self.suc:
            for mat in s.catloc:
                if mat.tl.lower() == ttl.lower():
                    result.append((s.nom,mat))
        return result