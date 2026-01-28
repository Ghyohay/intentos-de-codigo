tt=0
while True:
    art = input ("desea continuar ingresando articulos?")
    if art == "":
        pp = float (input ("ingrese precio del producto: $"))
        ct = input ("ingrese cantidad de productos:")
        gan = pp * .25
        print ("el 25% de ganancia por unidad es: $ " + str (gan))
        pg = pp + gan
        print ("El precio unitario es: $" + str(pg))
        ta = pg * float (ct)
        print ("El precio total por " + (ct) + " articulos es de: $" + str(ta))
        tt = tt + ta
    else:
        break
print ("El subtotal es: $" + str(tt))
iva = tt * .16
print ("El IVA es: $" + str(iva))
total = tt + iva 
print ("El TOTAL es de: $" + str (total))






