for i in range(1,4):
    total=0
    for j in range(1,5):
        print(f"ingrese precio del producto",{j})
        precio=int(input(f"precio: "))
        total=precio+total
    print(f"su total de venta en la categoria",{i}, "es de:",{total})
        