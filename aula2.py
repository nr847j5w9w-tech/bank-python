saldo:float = 1000

saque = float(input ("digite o valor do saque: "))


if saque > saldo:
    print ("saldo indisponivel")
elif saque <= 0:
    print ("não é possível saque negativo ou zero")
else:
    saldo -= saque
    print (f"saque realizado, saldo atualizado: R$ {saldo:.2f}")




