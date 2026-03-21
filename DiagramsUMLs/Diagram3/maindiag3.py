from DiagramUML3 import *

libros = [Libro(100,"Cien años de soledad",1967,True,"Gabriel García Márquez","978-0307474728","Novela"),
    Libro(110,"Don Quijote de la Mancha",1605,True,"Miguel de Cervantes","978-8420412146","Clásico"),
    Libro(120,"1984",1949,True,"George Orwell","978-0451524935","Distopía"),
    Libro(130,"El Hobbit",1937,True,"J.R.R. Tolkien","978-0547928227","Fantasía"),
    Libro(140,"Fahrenheit 451",1953,True,"Ray Bradbury","978-1451673319","Ciencia ficción"),
    Libro(150,"La Odisea",-800,True,"Homero","978-0140268867","Épico"),
    Libro(160,"Orgullo y prejuicio",1813,True,"Jane Austen","978-1503290563","Romance"),
    Libro(170,"Crónica de una muerte anunciada",1981,True,"Gabriel García Márquez","978-0307387295","Novela"),
    Libro(180,"El código Da Vinci",2003,True,"Dan Brown","978-0307474278","Misterio"),
    Libro(190,"Harry Potter y la piedra filosofal",1997,True,"J.K. Rowling","978-8478884452","Fantasía")]

revistas = [Revista(200,"National Geographic",2023,True,120,"Mensual"),
    Revista(210,"Time",2024,True,85,"Semanal"),
    Revista(220,"Forbes",2023,True,200,"Mensual"),
    Revista(230,"Muy Interesante",2022,True,150,"Mensual"),
    Revista(240,"Scientific American",2023,True,98,"Mensual"),
    Revista(250,"Vogue",2024,True,300,"Mensual"),
    Revista(260,"PC Gamer",2023,True,75,"Mensual"),
    Revista(270,"Historia National Geographic",2022,True,60,"Mensual"),
    Revista(280,"Auto Bild",2023,True,45,"Quincenal"),
    Revista(290,"Rolling Stone",2024,True,130,"Mensual")]

materialdigital = [MaterialDigital(300,"Curso Python Básico",2023,True,"PDF","http://example.com/python.pdf",15.5),
    MaterialDigital(310,"Manual de Java",2022,True,"PDF","http://example.com/java.pdf",20.0),
    MaterialDigital(320,"Tutorial HTML",2021,True,"Video","http://example.com/html.mp4",150.3),
    MaterialDigital(330,"Guía CSS",2023,True,"PDF","http://example.com/css.pdf",10.2),
    MaterialDigital(340,"Curso JavaScript",2024,True,"Video","http://example.com/js.mp4",200.0),
    MaterialDigital(350,"Introducción a SQL",2022,True,"PDF","http://example.com/sql.pdf",18.7),
    MaterialDigital(360,"Curso de Redes",2023,True,"Video","http://example.com/redes.mp4",300.5),
    MaterialDigital(370,"Guía de Linux",2021,True,"PDF","http://example.com/linux.pdf",12.4),
    MaterialDigital(380,"Curso C++",2022,True,"Video","http://example.com/cpp.mp4",250.0),
    MaterialDigital(390,"Fundamentos de IA",2024,True,"PDF","http://example.com/ia.pdf",22.1)]


usuarios = [Usuario(2801,"Danna","dannapat28@gmail.com",3),
    Usuario(1111,"Carlos","carlos@gmail.com",5),
    Usuario(2222,"María","maria@gmail.com",2),
    Usuario(3333,"Luis","luis@gmail.com",4),
    Usuario(4444,"Sofía","sofia@gmail.com",3),
    Usuario(5555,"Jorge","jorge@gmail.com",5),
    Usuario(6666,"Laura","laura@gmail.com",2),
    Usuario(7777,"Pedro","pedro@gmail.com",4),
    Usuario(8888,"Elena","elena@gmail.com",3),
    Usuario(9999,"Diego","diego@gmail.com",5)]

bibliotecarios = [Bibliotecario(1504,"Jimmy","elprofemaschingon@gmail.com"),
    Bibliotecario(1010,"Lucía","lucia@gmail.com"),
    Bibliotecario(2020,"Miguel","miguel@gmail.com"),
    Bibliotecario(3030,"Patricia","patricia@gmail.com"),
    Bibliotecario(4040,"Ricardo","ricardo@gmail.com"),
    Bibliotecario(5050,"Fernanda","fernanda@gmail.com"),
    Bibliotecario(6060,"Raúl","raul@gmail.com"),
    Bibliotecario(7070,"Claudia","claudia@gmail.com"),
    Bibliotecario(8080,"Hugo","hugo@gmail.com"),
    Bibliotecario(9090,"Daniela","daniela@gmail.com")]

sucursales = [Sucursal(601,"Centro (Libros)"),
    Sucursal(602,"Norte (Revistas)"),
    Sucursal(603,"Sur (Material Digital)")]

sucursales[0].catloc = libros
sucursales[1].catloc = revistas
sucursales[2].catloc = materialdigital

catalogo_global = Catalogo(sucursales)

solicitudes_prestamo = []


while True:
    print("\n| ------- Biblioteca Dígital ------- |")
    print("(1) Iniciar Sesión Usuario")
    print("(2) Iniciar Sesión Empleado")
    print("(0) Salir")
    op = input("Selecciona: ")
    if op == "1":
        while True:
            idp = int(input("\n(0) Salir\nID Usuario (Ej:2801): "))
            if idp == 0:
                print("-- Regresando al Menú Principal... --")
                break
            us_act = None
            for u in usuarios:
                if u.idp == idp:
                    us_act = u
                    break
            if us_act:
                us_act.login()
                while True:
                    print("\n| ------- Menú Usuario ------- |")
                    print("(1) Ver datos")
                    print("(2) Actualizar Datos")
                    print("(3) Ver Catálogo")
                    print("(4) Solicitar Préstamo")
                    print("(5) Ver Préstamos")
                    print("(6) Devolver Préstamos")
                    print("(0) Salir")
                    opu = input("Opción: ")

                    if opu == "1":
                        us_act.Ver_dts()

                    elif opu == "2":
                        print("\n| ------- Actualizar Datos ------- |")
                        n = input("Nuevo nombre: ")
                        e = input("Nuevo email: ")
                        us_act.Act_prf(n,e)

                    elif opu == "3":
                        while True:
                            print("\n| ------- Catálogo ------- |")
                            print("(1) Buscar por Autor")
                            print("(2) Ver por Sucursal")
                            print("(0) Salir")
                            bus = input("Opción: ")

                            if bus == "1":
                                aut = input("Nombre del Autor: ")
                                res = catalogo_global.bus_au(aut)
                                if res:
                                    for m in res:
                                        print(f"- {m.tl} | {m.ap} | ({'Disponible' if m.dis else 'NO Disponible'})")
                                else:
                                    print("--- Sin Resultados ---")
                                break

                            elif bus == "2":
                                print("\n| ------- Sucursales ------- |")
                                for i in range(len(sucursales)):
                                    print(f"({i}) {sucursales[i].nom}")

                                s_idsuc = int(input("Sucursal: "))
                                if s_idsuc < 0 or s_idsuc >= len(sucursales):
                                    print("| ----- Sucursal inválida ----- |")
                                    continue

                                print(f"\n| ----- Materiales en la Sucursal {sucursales[s_idsuc].nom} ----- |")
                                for m in sucursales[s_idsuc].catloc:
                                    print(f"- {m.tl} | {m.ap} | {'Disponible' if m.dis else 'NO Disponible'}")
                                break

                            elif bus == "0":
                                print("-- Regresando al Menú Usuario... --")
                                break

                            else:
                                print("| ----- Opción Inválida ----- |")

                    elif opu == "4":
                        tit = input("Título del material: ")
                        encontrado = None

                        for s in sucursales:
                            for m in s.catloc:
                                if m.tl.lower() == tit.lower():
                                    encontrado = m
                                    break
                            if encontrado:
                                break

                        if encontrado:
                            if encontrado.dis:
                                pres = Prestamo(len(solicitudes_prestamo)+1, "Hoy","Pendiente", us_act, encontrado)
                                solicitudes_prestamo.append(pres)
                                print("\n-- Solicitud Enviada --")
                            else:
                                print("\n| ----- Material NO Disponible ---- |")
                        else:
                            print("\n -- Material NO Encontrado --")

                    elif opu == "5":
                        print("\n| ----- Préstamos Aprobados ----- |")
                        if not us_act.lsa:
                            print("\n-- No Tienes Préstamos --")
                        else:
                            for p in us_act.lsa:
                                print(f"ID:{p.idprs} | {p.mat.tl} | Fecha: {p.fi}")

                        print("\n| ------- Solicitudes ------- |")
                        mis_solicitudes = [p for p in solicitudes_prestamo if p.us == us_act]

                        if not mis_solicitudes:
                            print("-- No tienes solicitudes --")
                        else:
                            for p in mis_solicitudes:
                                print(f"({p.idprs}) {p.mat.tl} | Estado: {p.estado}")

                    elif opu == "6":
                        if not us_act.lsa:
                            print("\n-- No tienes préstamos --")
                        else:
                            for i in range(len(us_act.lsa)):
                                print(f"({i}) {us_act.lsa[i].mat.tl}")

                            sel = int(input("Selecciona préstamo: "))
                            if sel < 0 or sel >= len(us_act.lsa):
                                print("| ----- Selección inválida ----- |")
                                continue

                            dias = int(input("Días de retraso: "))
                            us_act.lsa[sel].devolver(dias)
                            us_act.lsa.pop(sel)

                    elif opu == "0":
                        print("-- Regresando al Menú Principal... --")
                        us_act = "salir_total"
                        break

                    else:
                        print("| ----- Opción Inválida ----- |")

                if us_act == "salir_total":
                    break
            else:
                print("| ----- Usuario no encontrado ----- |")

    elif op == "2":
        while True:
            idp = int(input("\n(0) Salir\nID Bibliotecario (Ej:1504): "))
            if idp == 0:
                print("-- Regresando al Menú Principal... --")
                break

            bib_act = None
            for b in bibliotecarios:
                if b.idp == idp:
                    bib_act = b
                    break

            if bib_act:
                bib_act.login()

                while True:
                    print("\n| ------ Menú Bibliotecario ------- |")
                    print("(1) Ver Datos")
                    print("(2) Actualizar Datos")
                    print("(3) Gestionar Préstamos")
                    print("(4) Transferir Material")
                    print("(0) Salir")
                    opb = input("Opción: ")

                    if opb == "1":
                        bib_act.Ver_dts()

                    elif opb == "2":
                        n = input("Nuevo nombre: ")
                        e = input("Nuevo email: ")
                        bib_act.Act_prf(n,e)

                    elif opb == "3":
                        if not solicitudes_prestamo:
                            print("-- Sin Préstamos Pendientes --")
                        else:
                            for i in range(len(solicitudes_prestamo)):
                                p = solicitudes_prestamo[i]
                                print(f"({i}) Usuario: {p.us.nom} | Material: {p.mat.tl} | Estado: {p.estado}")

                            sel = int(input("Selecciona solicitud: "))
                            accion = input("(A)probar\n(R)rechazar\nOpción: ").upper()

                            p_sel = solicitudes_prestamo[sel]

                            if accion == "A":
                                bib_act.gest_prest(p_sel.us, p_sel, solicitudes_prestamo)

                            elif accion == "R":
                                p_sel.estado = "Rechazado"
                                print("| ----- Préstamo rechazado ----- |")

                            else:
                                print("| ----- Opción inválida ----- |")

                    elif opb == "4":
                        tit = input("Material a Transferir: ")
                        m_trans = None

                        for s in sucursales:
                            for m in s.catloc:
                                if m.tl.lower() == tit.lower():
                                    m_trans = m
                                    break
                            if m_trans:
                                break

                        if m_trans:
                            for i in range(len(sucursales)):
                                print(f"({i}) {sucursales[i].nom}")

                            dest = int(input("Sucursal de Destino: "))
                            if dest < 0 or dest >= len(sucursales):
                                print("| ----- Sucursal inválida ----- |")
                                continue

                            m_trans.dis = False
                            bib_act.tns_mat(m_trans, sucursales[dest])
                        else:
                            print("-- Material NO Encontrado --")

                    elif opb == "0":
                        print("-- Regresando al Menú Principal... --")
                        break

                    else:
                        print("| ----- Opción Inválida ----- |")

            else:
                print("| ----- Bibliotecario no encontrado ----- |")

    elif op == "0":
        print("Saliendo del sistema...")
        break

    else:
        print("| ----- Opción inválida ----- |")