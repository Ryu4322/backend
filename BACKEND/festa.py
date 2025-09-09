idade = int(input("Insira sua idade: "))
#booleano - tipo de dado que pode ser verdadeiro ou falso
estudante = True
temConvite = False

#pode entrar
#se a pessoa tem mais de 7 anos e tem convite
#Ou se a pessoa tem menos de 18 anos e é estudante

if(idade >=18 and temConvite) or (idade < 18 and estudante):
   print("Entra no Baile😊")
else:
   print("não pode entrar!😁")