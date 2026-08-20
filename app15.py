#exercio 15 aula 07
km = float(input("how many kilometers were traveled: "))
day = int(input("how many days the car was rented: "))

price = (km*0.15) + (day*60)
print(f'the total price to be payed is €{price:.2f}')
