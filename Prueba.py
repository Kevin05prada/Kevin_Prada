banc = {10901:
            {"nombre": "Catalina", "contraseña": "Qwe1rt#a", "pin": 613902, "saldo": 10000},
        11123:
            {"nombre": "Miguel Triana", "contraseña": "A123bx$n", "pin": 190100, "saldo": 20000}}

print("Bienvenido al sistema tiene 3 opotunidades maximo para ingresar")
cantidad = 3
for i in range(cantidad):
    usuario = int(input("Ingrese su documento: "))
    print()
    for x in banc:
        if x == usuario:
            print("Bienvenido",banc[usuario]["nombre"])
            print()
            usuario1 = input("Ingrese la contraseña: ")
            if usuario1 == banc[usuario]["contraseña"]:
                print("Contraseña correcta")
                print("""
---MENU---
1. Ver saldo
2. Consignar
3. Retirar
4. Ver movivimento 
5. Salir
                      """)
                opc = int(input("Ingrese una opcion: "))
                while opc != 5:
                    match opc:
                        case 1:
                            print("saldo actual", banc[usuario]["saldo"])
                            
                        case 2:
                            saldo_actual = banc[usuario]["saldo"]
                            print("Saldo actual",banc[usuario]["saldo"])
                            print()
                            saldo_1 = int(input("Ingrese el valor a consignar (minomo a 5000): "))
                            banc[usuario]["saldo"] = saldo_1
                            if saldo_1 >= 5000:
                                    print("Saldo actual",banc[usuario]["saldo"])
                            else:
                                print("El saldo debe ser minimo a 5000")
                            
                        case 3:
                            saldo_retirar = banc[usuario]["saldo"]
                            print("Saldo actual",banc[usuario]["saldo"])
                            print()
                            saldo_2 = input("Ingrese el valor a retirar: ")
                            banc[usuario]["saldo"] = saldo_2
                            print("Saldo actual",banc[usuario]["saldo"])
                            
                        case 4:
                            print("Movimientos", banc[usuario]["saldo"])
                        
                        case 5:
                            break
                        case _:
                            print("Opcion invalida")
                            
                    print("""
---MENU---
1. Ver saldo
2. Consignar
3. Retirar
4. Ver movivimento 
5. Salir
                      """)       
                    opc = int(input("Ingrese una opcion: "))
                            
            else:
                print("Contraseña incorrecta")
        else:
            print("Documento no existe")
        break
    break