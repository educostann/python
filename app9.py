#exercicio 10 aula 07
real = float(input('quanto de dinheiro você tem na carteira? R$'))

dolar = real/5.20
euro = real/5.88

print(f'com R${real:.2f} você pode comprar US${dolar:.2f} ou €{euro:.2f}')