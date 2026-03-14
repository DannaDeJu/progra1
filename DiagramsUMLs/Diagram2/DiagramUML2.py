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
        print("Datos actualizados.")
        print(" ")

    def Ver_dts(self):
        print("| ----- Datos del Cliente ----- |")
        print("\nID:",self.idp)
        print("Nombre:",self.nom)
        print("Email:",self.eml)


class Cliente(Persona):
    def __init__(self,id_persona,nombre,email,puntos_fidelidad,historial_pedidos):
        super(). __init__(id_persona,nombre,email)
        self.pf = puntos_fidelidad
        self.hp = historial_pedidos

    def rl_ped(self,nv_ped):
        self.hp.append(nv_ped)
        self.pf += 5
        print("| -- El Pedido se Realizó con Exito. +5 de Fidelidad -- |"\
            f"\n| -- Total Puntos: {self.pf} -- |")
        
    def cons_his(self):
        print("| -------- Historial ------- |")
        if not self.hp:
            print("--No Hay Pedidos--")
        else:
            for i, ped in enumerate(self.hp):
                print(f"\n| ---- Pedido: ({i+1}) ---- |")
                print(f"ID: {ped.idped}")

                for prod in ped.prod:
                    if isinstance(prod, Bebida):
                        print(f"+ {prod.nomprod} ({prod.tem}) : {prod.clr_pf()} MXN")

                        if prod.modi:
                            print(" | - Extras - |:")
                            for m in prod.modi:
                                print(f"   + {m}")

                    else:
                        print(f"+ {prod.nomprod}: {prod.pb} MXN")
                
                print(f"Total: {ped.tl}MXN")
                print(f"Estado: {ped.est}")


class Empleado(Persona):
    def __init__(self,id_persona,nombre,email,id_empleado,rol):
        super(). __init__(id_persona,nombre,email)
        self.ide = id_empleado
        self.rol = rol

    def act_inv(self,ing,cant):
        print("| ---- Haz Actualizado el Inventario ---- |")
        print(f"--Ingrediente: {ing} | Cantidad: {cant}--")

    def cam_est_ped(self,ped,nv_est):
        ped.est = nv_est.upper()
        print(f"--Pedido ({ped.idped}) {nv_est}--")


class ProductoBase():
    def __init__(self,id_producto,nombre_producto,precio_base):
        self.idprod = id_producto
        self.nomprod = nombre_producto
        self.pb = precio_base


class Bebida(ProductoBase):
    def __init__(self,id_producto,nombre_producto,precio_base,tamaño,temperatura):
        super(). __init__(id_producto,nombre_producto,precio_base)
        self.tam = tamaño
        self.tem = temperatura
        self.modi = []

    def agr_ext(self, extra):
        self.modi.append(extra)
        print(f"--Extra a tu Pedido--")

    def clr_pf(self):
        return self.pb + (len(self.modi) * 5)


class Postre(ProductoBase):
    def __init__(self,id_producto,nombre_producto,precio_base,es_vegano,sin_gluten):
        super(). __init__(id_producto,nombre_producto,precio_base)
        self.veg = es_vegano
        self.glut = sin_gluten


class Pedido():
    def __init__(self,id_pedido,estado,total,cliente):
        self.idped = id_pedido
        self.prod = []
        self.est = estado
        self.tl = total
        self.cl = cliente

    def clc_tl(self):
        self.tl = 0
        for t in self.prod:
            if isinstance(t, Bebida):
                self.tl += t.clr_pf() 
            else:
                self.tl += t.pb

    def vld_stk(self, inv, ing):
        for ing, cant in ing.items():
            if inv.ingredientes.get(ing, 0) < cant:
                inv.notificar_Faltante(ing)
                return False
        print(f"[ÉXITO]: Stock validado correctamente para el pedido #{self.id}.")
        return True


class Inventario():
    def __init__(self,ingredientes):
        self.ing = ingredientes

    def red_stk(self,nom,cant):
        if nom in self.ing:
            if self.ing[nom] < cant:
                self.not_falt(nom)
            else:
                self.ing[nom] -= cant
                print(f"--Stock Actualizado: {nom} = {self.ing[nom]}--")
                if self.ing[nom] == 0:
                    self.not_falt(nom)
        else:
            print("| ------- Ingrediente No Encontrado ------- |")

    def not_falt(self,nom):
        print(f"| --- El Ingrediente {nom} está agotado --- |")

    def most_inv(self):
        print("| ------- Inventario ------- |")
        for ing, cant in self.ing.items():
            print(f"{ing}: {cant}")