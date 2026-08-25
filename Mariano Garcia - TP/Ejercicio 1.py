#Ejercicio #1 - Caja de Kiosco#

name=""
product_count=""
product_count_valid=False
product_price_valid=False
products=[]
discount_answer_valid=False
total_cost=0
total_cost_discount=0
total_savings=0
err_message="ERROR---"

while not name.isalpha() :
    name=""
    name = input('Ingrese su nombre:')
    if not name.isalpha():
        print("El nombre ingresado es inválido.")

def valid_number(num):

    if not num.isnumeric():
            print(err_message+"No ha ingresado un número válido. Debe ser mayor a cero y entero.") 
    else:
        num.strip(" ") #Elimino cualquier espacio.
        num=float(num) #Convierto el 'str' a 'float'. Si el usuario envió un float, lo conservo. De lo contrario, no importa.
        if num <= 0:
            print(err_message+"Debe ingresar un número mayor a cero.")
            return False
        elif not num % 1 == 0:
            print(err_message+"Debe ingresar un número entero.")
            return False
        else:
            return True


while not product_count_valid:
    product_count=''
    product_count=input('Ingrese cantidad de artículos a comprar:')

    #validaciones
    valid_input=valid_number(product_count)

    if valid_input:
        valid_input=False
        product_count_valid=True
        product_count=int(product_count)
    else:
        continue


for i in range(0,product_count):
    valid_input=False
    while not valid_input:
        product_number=i+1
        discount=False
        discount_answer_valid=False
        price=input(f'Ingrese el precio del producto #{product_number}:')

        valid_input=valid_number(price)
        
        if valid_input:
            price=int(price)
            total_cost+=price
            price_total=0
            
            while not discount_answer_valid:

                discount=input('Este producto tiene descuento? (y/n)')
                if discount == 'y' or discount == 'n':
                    discount_answer_valid=True
                    discount_answer=discount
                    if discount== 'y':
                        discount = True
                    else:
                        discount = False
                else:
                    print(err_message+"Ingrese solo 'y', para SI o 'n', para NO.")
                    continue

                if discount:
                    total_savings += price*0.1
                    price_total=price*0.9
                else:
                    price_total=price

                total_cost_discount += price_total

                product_text=(f"Producto #{product_number} - Precio: {price_total:.2f} - Usó descuento? : ({discount_answer})\n")
                products.append(product_text)


mean=total_cost_discount / product_count

'- Devolución de resultados -'
print("--------------------------")

print("Cliente: " + name +".")
print("Productos comprados: " + str(product_count))

for i in products:
    print(i)

print("--------------------------")

print(f"A pagar sin descuento: {total_cost}")
print(f"A pagar con descuentos: {total_cost_discount:.2f}")
print(f"Ahorro total: {total_savings:.2f}")
print(f"Promedio por producto: {mean:.2f}")

print("--------------------------")