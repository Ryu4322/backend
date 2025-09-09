peso = float (input("Insira o peso"))
altura = float (input("Insira o Altura"))

imc = peso / (altura * altura)

print("Seu imc e ", imc)

if imc <= 18.5:
      print("Esta abaixo do peso!")
elif(imc <= 24.9):
    print("Esta peso normal")
elif(imc <= 29.9):
    print("Esta acima do peso")
elif(imc <= 39.9):
     print("Obesidade grau 1!")
elif(imc <= 40):
     print("Obesidade grau 2")
