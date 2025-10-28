
#ATIVIDADE 01

# nome  =   input("Digite seu nome: ")
#idade  =   input("Digite sua idade: ")
#cidade =   input("digite o nome de sua cidade: ")
#print("Seu nome é " +nome+ " , você tem: " +idade+ " anos de idade" " e sua cidade se chama " +cidade)

#ATIVIDADE 02
try:
    a   =   float(input("Digite o primeiro numero: "))
    b   =   float(input("Digite o segundo numero: "))
except ValueError:
    print("Por favor, insira apenas numeros")

adi     =   a+b
sub     =   a-b
mul     =   a*b
div     =   a/b

print("A soma: " +str(adi))
print("A subtracao: " +str(sub))
print("A multiplicacão: " +str(mul))
print("A divisao: " +str(div))