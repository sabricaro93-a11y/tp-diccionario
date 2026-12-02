def crear_venta(cliente,vendedor,orden):
    dic = {
            "cliente": cliente,
            "vendedor": vendedor,
            "orden": orden,
            "productos":[]
    }
def mostrar(dic:dict):
    print("cliente", dic["cliente"])
    print("vendedor", dic["vendedor"])
    print("orden", dic["orden"])
    if len(dic["productos"]) == 0:
        print("no hay productos cargados")
    else:
        print("productos: ")
        for elem in dic["productos"]:
            print("- ", elem)
def listar_venta(lista:list):
    if len(lista) == 0:
        print("no tiene elementos")
    else:
        cont = 0 
        for elem in lista:
            print("id:", cont)
            cont += 1
            mostrar(elem)
def total(lista:list):
    suma = 0
    for elemento in lista:
        suma += elemento
    return suma