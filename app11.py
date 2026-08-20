#exercicio 11 aula 07
largura = float(input("Digite a largura da parede em metros: "))
altura = float(input("Digite a altura da parede em metros: "))

area = largura * altura
tinta = area / 2

print(f'a area da parede é {area:.2f}m² e a quantidade de tinta necessária para pinta-la é {tinta:.2f}l')