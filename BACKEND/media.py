#entrada de dados
nota1 = float(input("insira a primeira nota"))
nota2 = float(input("insira a segunda nota"))
nota3 = float(input("insira a terceira nota"))
nota4 = float(input("insira a quarta nota"))


#processamento de dados
notaFinal = (nota1 + nota2 + nota3 + nota4 )/ 4

#saída
print("A nota final é ", notaFinal)

if notaFinal < 60:
      print("O aluno está reprovado!")
elif(notaFinal < 70):
    print("O aluno foi mediano")
elif(notaFinal < 80):
    print("O aluno foi muito bom")
else:
     print("O aluno foi excelente!")
