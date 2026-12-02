from funtions import *
lista_ventas = []
def menu():
    print("1.crear venta")
    print("2.listar venta")
    print("3.total")
    print("4.agregar a lista ")
    print("5. ver lista ")
    op = int(input("ingrese una opcion"))
    return op

while True:
    op = menu()
    if op == 1:
        crear_venta(len(lista_ventas) + 1000,
                        input("ingrese el nombre del cliente"),
                        input("ingrese el nombre del vendedor"))
        cliente = crear_venta(cliente, vendedor, orden)
        lista_ventas.append(cliente.copy())
    elif op == 2:
        listar_venta(lista_ventas)
    elif op == 3:
        res = total(lista_ventas)
        print(res)
    elif op == 4:
        agre = int(input("agrege el elemento "))
        lista_ventas.append(agre)
    elif op == 5:
        print(lista_ventas)