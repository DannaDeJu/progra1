from DiagramUML1 import *

usuarios = [ Usuario(2801, "Danna", "danniuxuwu07@mail.com", "2256982767"),
    Usuario(7391, "María", "maria23@mail.com", "2214567890"),
    Usuario(1654, "Luis", "luisito@mail.com", "2223456789"),
    Usuario(9082, "Fernanda", "fer_98@mail.com", "2235678901"),
    Usuario(3147, "Carlos", "carlos_01@mail.com", "2246789012"),
    Usuario(5568, "Ana", "ana_gomez@mail.com", "2257890123"),
    Usuario(7713, "Jorge", "jorge_dev@mail.com", "2268901234"),
    Usuario(2496, "Sofía", "sofia_star@mail.com", "2279012345"),
    Usuario(8642, "Ricardo", "richi@mail.com", "2280123456"),
    Usuario(5930, "Valeria", "vale_22@mail.com", "2291234567")]

empleados = [Empleado(1184, "Alejandro", "admin1@mail.com", "2301111111", "ADMIN"),
    Empleado(7729, "Patricia", "admin2@mail.com", "2312222222", "ADMIN"),
    Empleado(3495, "Miguel", "taquilla1@mail.com", "2323333333", "TAQUILLERO"),
    Empleado(6803, "Daniela", "taquilla2@mail.com", "2334444444", "TAQUILLERO"),
    Empleado(9127, "Roberto", "limpieza1@mail.com", "2345555555", "LIMPIEZA"),
    Empleado(4578, "Gabriela", "limpieza2@mail.com", "2356666666", "LIMPIEZA"),
    Empleado(2039, "Eduardo", "taquilla3@mail.com", "2367777777", "TAQUILLERO"),
    Empleado(7614, "Camila", "limpieza3@mail.com", "2378888888", "LIMPIEZA"),
    Empleado(8941, "Héctor", "taquilla4@mail.com", "2389999999", "TAQUILLERO"),
    Empleado(3357, "Lucía", "limpieza4@mail.com", "2390000000", "LIMPIEZA")]
personas = usuarios + empleados

peliculas = [Pelicula("Toy Story","A"),
    Pelicula("Frozen","A"),
    Pelicula("Coco","A"),
    Pelicula("Shrek","A"),
    Pelicula("Moana","A"),
    Pelicula("Encanto","A"),
    Pelicula("Zootopia","A"),
    Pelicula("Up","A"),
    Pelicula("Intensamente","A"),
    Pelicula("El Rey León","A")]

salas = [Sala(5412,"Sala 1","Zona A",50,False),
    Sala(8734,"Sala 2","Zona B",60,False),
    Sala(1298,"Sala 3","Zona C",55,True),
    Sala(7641,"Sala 4","Zona D",65,False),
    Sala(9823,"Sala 5","Zona E",45,True),
    Sala(3476,"Sala 6","Zona F",70,False),
    Sala(6085,"Sala 7","Zona G",40,True),
    Sala(2159,"Sala 8","Zona H",75,True),
    Sala(7904,"Sala 9","Zona I",80,False),
    Sala(4562,"Sala 10","Zona J",90,True)]

funciones = [Funcion(1,peliculas[0],salas[0],"10:00",80),
    Funcion(2,peliculas[1],salas[1],"12:00",90),
    Funcion(3,peliculas[2],salas[2],"14:00",100),
    Funcion(4,peliculas[3],salas[3],"13:00",95),
    Funcion(5,peliculas[4],salas[4],"14:00",100),
    Funcion(6,peliculas[5],salas[5],"15:00",105),
    Funcion(7,peliculas[6],salas[6],"16:00",110),
    Funcion(8,peliculas[7],salas[7],"17:00",115),
    Funcion(9,peliculas[8],salas[8],"18:00",120),
    Funcion(10,peliculas[9],salas[9],"19:00",125)]

promociones = [Promocion(5,"Descuento 5%",5,"2026"),
    Promocion(10,"Descuento 10%",10,"2026"),
    Promocion(15,"Descuento 15%",15,"2026"),
    Promocion(20,"Descuento 20%",20,"2026"),
    Promocion(25,"Descuento 25%",25,"2026"),
    Promocion(30,"Descuento 30%",30,"2026"),
    Promocion(35,"Descuento 35%",35,"2026"),
    Promocion(40,"Descuento 40%",40,"2026"),
    Promocion(45,"Descuento 45%",45,"2026"),
    Promocion(50,"Descuento 50%",50,"2026")]

productos = [Producto(1,"Palomitas",70),
    Producto(2,"Refresco",45),
    Producto(3,"Nachos",65),
    Producto(4,"Hot Dog",50),
    Producto(5,"Chocolate",30),
    Producto(6,"Agua",25),
    Producto(7,"Gomitas",20),
    Producto(8,"Helado",40),
    Producto(9,"Café",35),
    Producto(10,"Combo Familiar",150)]

stock = {1:20,2:20,3:20,4:20,5:20,
    6:20,7:20,8:20,9:20,10:20}

for u in usuarios:
    u.promos_disponibles = promociones.copy()

def menu_admin():

    while True:
        print("\n--- Admin ---")
        print("1.Gestionar Funciones de Cine")
        print("2.Gestionar Salas")
        print("3.Gestionar Productos")
        print("0.Salir")

        op = input("Opción: ")
        if op == "1":
            gestionar_funciones()
        elif op == "2":
            gestionar_salas()
        elif op == "3":
            gestionar_productos()
        elif op == "0":
            break

def gestionar_funciones():
    print("\n| ----- Funciones ----- |")
    for f in funciones:
        print("ID:",f.id,"Película:",f.pelicula.titulo)
    idf = int(input("ID (0 cancelar): "))
    if idf == 0:
        return

    for f in funciones:
        if f.id == idf:
            print("1.Modificar horario")
            print("2.Modificar precio")
            print("3.Eliminar")

            op = input("Opción: ")
            if op == "1":
                f.horario = input("Nuevo horario: ")
            elif op == "2":
                f.pb = float(input("Nuevo precio: "))
            elif op == "3":
                funciones.remove(f)
            return

def gestionar_salas():
    for s in salas:
        print("ID:",s.id,"Nombre:",s.nombre)
    ids = int(input("ID (0 cancelar): "))
    if ids == 0:
        return

    for s in salas:
        if s.id == ids:
            s.nombre = input("Nuevo nombre: ")
            s.capacidad = int(input("Nueva capacidad: "))

def gestionar_productos():
    for p in productos:
        print("ID:",p.id,p.nom,"Stock:",stock[p.id])
    idp = int(input("ID (0 cancelar): "))
    if idp == 0:
        return

    for p in productos:
        if p.id == idp:
            print("1.Modificar precio")
            print("2.Modificar stock")
            print("3.Eliminar")

            op = input("Opción: ")
            if op == "1":
                p.prc = float(input("Nuevo precio: "))
            elif op == "2":
                stock[p.id] = int(input("Nuevo stock: "))
            elif op == "3":
                productos.remove(p)
                stock.pop(p.id)
            return

def menu_usuario(u):

    while True:

        print("\n1.Crear Reserva")
        print("2.Ver Productos")
        print("3.Comprar Comida")
        print("4.Pagar")
        print("5.Cancelar Reserva")
        print("6.Ver Datos")
        print("7.Actualizar Datos")
        print("0.Logout")

        op = input("Opción: ")
        if op == "1":
            for f in funciones:
                print("ID:",f.id,f.pelicula.titulo,f.horario)
            idf = int(input("ID función (0 cancelar): "))
            if idf == 0:
                continue

            for f in funciones:
                if f.id == idf:
                    disp = f.asientos_disponibles()
                    print("Disponibles:",disp)
                    cant = int(input("Cantidad: "))
                    asientos = []
                    for i in range(cant):
                        a = int(input(f"Asiento {i+1}: "))
                        asientos.append(a)
                    u.crear_reserva(f,asientos)
        elif op == "2":
            for p in productos:
                print(p.id,p.nom,p.prc,"Stock:",stock[p.id])
        elif op == "3":
            idp = int(input("ID producto: "))
            cant = int(input("Cantidad: "))
            if stock[idp] >= cant:
                stock[idp] -= cant
                for p in productos:
                    if p.id == idp:
                        u.agregar_producto(p,cant)
        elif op == "4":
            u.pagar()
        elif op == "5":
            u.cancelar_reserva()
        elif op == "6":
            u.Ver_dts()
        elif op == "7":
            email = input("Nuevo email: ")
            tel = input("Nuevo teléfono: ")
            u.Ac_dts(email,tel)
        elif op == "0":
            u.cancelar_todo_si_sale()
            u.logout()
            break

def menu_empleado(e):
    while True:
        print("\n1.Marcar Entrada")
        print("2.Admin" if e.rol=="ADMIN" else "2.Logout")
        op = input("Opción: ")

        if op == "1":
            e.marcar_entrada()
        elif op == "2" and e.rol=="ADMIN":
            menu_admin()
        else:
            break

while True:
    print("\n| ----- Sistema Cine ----- |")
    id_ing = int(input("ID (0 salir): "))

    if id_ing == 0:
        break
    encontrado=False
    for u in usuarios:
        if u.id == id_ing:
            u.login()
            menu_usuario(u)
            encontrado=True
    for e in empleados:
        if e.id == id_ing:
            e.login()
            menu_empleado(e)
            encontrado=True
    if not encontrado:
        print("ID no encontrado.")