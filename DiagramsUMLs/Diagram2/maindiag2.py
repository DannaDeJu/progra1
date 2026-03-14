from DiagramUML2 import *

clientes = [Cliente(2801,"Danna","dannapat28@gmail.com",5,[]),
    Cliente(1111,"Yael","carlos@gmail.com",10,[]),
    Cliente(2222,"Maria","maria@gmail.com",3,[]),
    Cliente(3333,"Luis","luis@gmail.com",7,[]),
    Cliente(4444,"Fernanda","fer@gmail.com",12,[]),
    Cliente(5555,"Jorge","jorge@gmail.com",2,[]),
    Cliente(6666,"Valeria","vale@gmail.com",6,[]),
    Cliente(7777,"Pedro","pedro@gmail.com",4,[]),
    Cliente(8888,"Sofia","sofia@gmail.com",9,[]),
    Cliente(9999,"Ricardo","ricardo@gmail.com",1,[])]

empleados = [Empleado(1504,"Jimmy","elmejorprofe1@gmail.com","Em100","GERENTE"),
    Empleado(1010,"Ana","ana@empresa.com","Em111","GERENTE"),
    Empleado(2020,"Luis","luis@empresa.com","Em222","BARISTA"),
    Empleado(3030,"Marta","marta@empresa.com","Em333","MESERO"),
    Empleado(4040,"David","david@empresa.com","Em444","BARISTA"),
    Empleado(5050,"Carlos","carlos@empresa.com","Em555","BARISTA"),
    Empleado(6060,"Elena","elena@empresa.com","Em666","MESERO"),
    Empleado(7070,"Raul","raul@empresa.com","Em777","BARISTA"),
    Empleado(8080,"Patricia","paty@empresa.com","Em888","MESERO"),
    Empleado(9090,"Lucia","lucia@empresa.com","Em999","MESERO")]

bebidas = [Bebida(10,"Americano",45,"Grande","FRIO"),
    Bebida(11,"Latte",50,"Grande","CALIENTE"),
    Bebida(12,"Capuccino",48,"Mediano","CALIENTE"),
    Bebida(13,"Mocha",55,"Grande","CALIENTE"),
    Bebida(14,"Chocolate",40,"Mediano","CALIENTE"),
    Bebida(15,"Frappuccino",60,"Grande","FRIO"),
    Bebida(16,"Espresso",35,"Chico","CALIENTE"),
    Bebida(17,"Té Chai",42,"Mediano","CALIENTE"),
    Bebida(18,"Matcha Latte",58,"Grande","FRIO"),
    Bebida(19,"Cold Brew",50,"Grande","FRIO")]

postres = [Postre(20,"Red Velvet",50,False,False),
    Postre(21,"Cheesecake",55,False,True),
    Postre(22,"Brownie",40,False,False),
    Postre(23,"Galleta Chocolate",25,True,False),
    Postre(24,"Pastel Zanahoria",45,True,True),
    Postre(25,"Muffin Arándano",35,False,True),
    Postre(26,"Cupcake Vainilla",30,True,False),
    Postre(27,"Donut Glaseada",20,False,False),
    Postre(28,"Tarta Manzana",38,True,True),
    Postre(29,"Brownie Vegano",42,True,True)]

ingredientes = {"azucar": 220,
    "leche": 200,
    "crema": 102,
    "canela": 98,
    "cacao": 86,
    "vainilla": 139,
    "caramelo": 58,
    "leche condensada": 168,
    "leche evaporada": 157,
    "chantilly": 76}
inventario = Inventario(ingredientes)



pedido_id = 1
pedidos = []
while True:
    print("\n| ------- Sistema Cafetería ------- |")
    print("(1) Iniciar sesión Cliente")
    print("(2) Iniciar sesión Empleado")
    print("(0) Salir")
    op = input("Selecciona: ")

    if op == "1":
        idc = int(input("\nID cliente (Ej: 2801): "))
        cli_act = None
        for c in clientes:
            if c.idp == idc:
                cli_act = c
                break
        if cli_act:
            cli_act.login()

            while True:
                print("\n| ------- Menú Cliente ------- |")
                print("(1) Ver datos")
                print("(2) Actualizar perfil")
                print("(3) Realizar pedido")
                print("(4) Ver historial")
                print("0. Salir")
                opc = input("Opción: ")

                if opc == "1":
                    cli_act.Ver_dts()

                elif opc == "2":
                    n = input("Nuevo nombre: ")
                    e = input("Nuevo email: ")
                    cli_act.Act_prf(n,e)

                elif opc == "3":
                    pedido = Pedido(pedido_id,"PENDIENTE",0,cli_act)
                    while True:
                        print("\n| ----- Productos Para Comprar ----- |")
                        print("(1) Bebidas")
                        print("(2) Postres")
                        print("(3) Terminar pedido")
                        op2 = input("\nOpción: ")

                        if op2 == "1":
                            while True:
                                print("\n| ------- Bebidas ------- |")
                                for b in bebidas:
                                    print(f"({b.idprod}) {b.nomprod}: {b.pb} MXN")
                                print("| (0) Cancelar Acción |")

                                pid = int(input("\nID bebida: "))
                                if pid == 0:
                                    print("--Selección cancelada--")
                                    break
                                encontrada = False

                                for b in bebidas:
                                    if b.idprod == pid:
                                        while True:
                                            print("\n| ----- Temperatura ----- |")
                                            print("(1) CALIENTE")
                                            print("(2) FRIO")
                                            optem = input("\nElige: ")
                                            if optem == "1":
                                                tem = "CALIENTE"
                                                break
                                            elif optem == "2":
                                                tem = "FRIO"
                                                break
                                            else:print("--Opción Inválida--")

                                        nb = Bebida(b.idprod,b.nomprod,b.pb,b.tam,tem)
                                        
                                        while True:
                                            print("\n| ----- Modificadores ----- |")
                                            for ing in inventario.ing:
                                                print(f"- {ing}")
                                            print("| (0) Terminar modificadores |")
                                            mod = input("\nExtra: ").lower()
                                            if mod == "0":
                                                break
                                            if mod in inventario.ing:
                                                nb.agr_ext(mod)
                                                print(f"-- {mod} agregado --")
                                            else:
                                                print("--Ingrediente no disponible--")
                                            
                                        pedido.prod.append(nb)
                                        print(f"--Bebida Agregada--")
                                        encontrada = True
                                        break

                                if encontrada: break
                                else: print("--Opción Inválida--")

                        elif op2 == "2":
                            while True:
                                print("\n| ------- Postres ------- |")
                                print("(0) Cancelar Acción")

                                for p in postres:
                                    print(f"({p.idprod}) {p.nomprod}: {p.pb} MXN")
                                pid = int(input("\nID postre: "))
                                if pid == 0:
                                    print("--Selección cancelada--")
                                    break
                                encontrado = False

                                for p in postres:
                                    if p.idprod == pid:
                                        np = Postre(p.idprod,p.nomprod,p.pb,p.veg,p.glut)
                                        pedido.prod.append(np)
                                        print("--Postre Agregado--")
                                        encontrado = True
                                        break
                                if encontrado:break
                                else:print("--Opción Inválida--")
                        elif op2 == "3":
                            break

                    pedido.clc_tl()
                    cli_act.rl_ped(pedido)
                    pedidos.append(pedido)
                    pedido_id += 1
                elif opc == "4":
                    cli_act.cons_his()
                elif opc == "0":
                    break

        else:
            print("--ID Cliente no Valida--")


    elif op == "2":
        ide = input("\nID empleado (Ej: Em100): ")
        emp_act = None

        for e in empleados:
            if e.ide == ide:
                emp_act = e
                break
        if emp_act:
            emp_act.login()

            while True:
                print("\n| ------- Menú Empleado ------- |")
                print("(1) Ver Datos")
                print("(2) Actualizar Datos")
                print("(3) Actualizar inventario")
                print("(4) Cambiar Estado del Pedido")
                print("(0) Salir")
                op3 = input("Opción: ")

                if op3 == "1":
                    emp_act.Ver_dts()
                elif op3 == "2":
                    n = input("Nuevo nombre: ")
                    e = input("Nuevo email: ")
                    emp_act.Act_prf(n,e)
                elif op3 == "3":
                    inventario.most_inv()
                    nom = input("\n+ Ingrediente : ")
                    cant = int(input("+ Cantidad a reducir: "))
                    inventario.red_stk(nom,cant)
                    emp_act.act_inv(nom,cant)
                elif op3 == "4":
                    if not pedidos:
                        print("No hay pedidos")
                    else:
                        print("| ------- Pedidos Realizados ------- |")
                        for p in pedidos:
                            print(f"Pedido({p.idped})")
                            print(f"Cliente: {p.cl.nom}")
                            print(f"Estado: {p.est}")

                        pid = int(input("\nID pedido: "))
                        nuevo = input("Nuevo estado (PENDIENTE|PREPARADO|ENTREGADO): ")

                        for p in pedidos:
                            if p.idped == pid:
                                emp_act.cam_est_ped(p,nuevo)

                elif op3 == "0":
                    break
                else:
                    print("--Opción Invalida--")
    
        else:
            print("--ID Empleado no Valida--")

    elif op == "0":
        print("-- Saliendo... --")
        break