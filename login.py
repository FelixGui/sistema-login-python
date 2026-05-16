tentativas = 0
tentativas2 = 0
print ("Digite o usuário")
usuario = input ()
while usuario != "admin":
    tentativas = tentativas + 1
    print ("Usuário incorreto")

    if tentativas == 3:
        print ("limite de tentativas atingido.")
        break
    
    print ("Digite o usuário")
    usuario = input ()
if usuario == "admin":
    print ("Digite a senha")
    senha = input ()
    while senha != "123":
        tentativas2 = tentativas2 + 1
        print ("Senha incorreta")

        if tentativas2 == 3:
            print ("limite de tentativas atingido.")
            break
    
        print ("Digite a senha")
        senha = input ()
    if senha == "123":
     print ("Login feito com sucesso!")