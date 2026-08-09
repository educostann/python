#exercicio 08 aula 07

metro = float(input('uma distancia em metros: ')) 

decimetros = metro*10
centimetros = metro*100
milimetros = metro*1000

decametros = metro/10
hectometros = metro/100
quilometros = metro/1000

print(f'a distancia de {metro} metros corresponde a '
       f'{decimetros:.0f}dm, {centimetros:.0f}cm, {milimetros:.0f}mm, '
         f'{decametros:.0f}dam, {hectometros:.0f}hm e {quilometros:.0f}km')

# \n pode ser usado para quebrar a linha, porem preciso utilizar o f'' para que ele funcione, e o :.0f para que ele nao mostre casas decima
