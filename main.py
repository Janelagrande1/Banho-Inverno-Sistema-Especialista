# Sistema especialista para banho de inverno
# Bruno SL

print("\n ===============================================")
print("  + Sistema Especialista para Banho no Inverno.")
print("     Tudo que você precisa fazer\n     antes de tirar a roupa e passar frio.")
print(" ===============================================\n")
print(" (i) Responda com s ou n.\n     (s = sim / n = não).")
print(" -----------------------------------------------\n")

# Perguntas sobre o banho do usuário
perguntas = [
    " - Você está no banheiro agora? ", # 0
    " - Você tem cabelo comprido? ", # 1
    " - O Banheiro é seu? (n = Se Você for Visitante.) ", # 2
    " - Possuí sabonete no banheiro? ", # 3
    " - O sabonete é seu? ", # 4
    " - Possuí toalha no banheiro? ", # 5
    " - A toalha é sua? ", # 6
    " - Possuí shampoo no banheiro? ", # 7
    " - O shampoo é seu? ", # 8
    " - O shampoo está quase acabando? ", # 9
    " - Possuí condicionador no banheiro? ", # 10
    " - O condicionador é seu? ", # 11
    " - O condicionador está quase acabando? ", # 12
    " - Existe alguma superfície limpa e seca no banheiro? ", # 13
    " - Você ja escolheu suas roupas? ", # 14
    " - As roupas limpas estão no banheiro? ", # 15
    " - Você está usando chinelos? ", # 16
    " - Possuí chinelos no banheiro? ", # 17
    " - Os chinelos são do tamanho do seu pé ou maior? ", # 18
    " - As janelas do banheiro estão fechadas? ", # 19
    " - O registro do chuveiro da choque ao ligar? ", # 20
    " - Você alcança a regulagem de temperatura do chuveiro? " # 21
]

# Lista de itens a serem lembrados
lembretes = [
    " Por Favor, Entre no Banheiro. ", # 0
    " --------- cabelo comprido ", # 1
    " --------- banheiro visitante ", # 2
    " [] - Pegar Sabonete. ", # 3
    " --------- sabonete ", # 4"
    " [] - Pegar Toalha. ", # 5
    " --------- toalha ", # 6
    " [] - Pegar Shampoo. ", # 7
    " --------- shampoo ", # 8
    " --------- shampoo ", # 9
    " [] - Pegar Condicionador. ", # 10
    " --------- condicionador ", # 11
    " --------- condicionador ", # 12
    " [] - Pegar Cadeira. ", # 13
    " [] - Escolher o que Vestir. ", # 14
    " [] - Pegar Roupas Limpas. ", # 15
    " [] - Pegar Chinelos. ", # 16
    " --------- chinelos ", # 17
    " --------- chinelos ", # 18
    " [] - Fechar Janelas. ", # 19
    " Use o chinelo na mão para ligar o chuveiro. ", # 20
    " Use uma cadeira para alcançar a regulagem de temperatura. " # 21 
]

# Respostas do Usúario

marcalista = ["n"] * (len(perguntas))

# Restrição de perguntas

vaipergunta = ["s"] * (len(perguntas))

# Regras

while input(perguntas[0]) != "s": # dentro do banheiro
    print("\n (i)" + lembretes[0] + " \n")

if input("\n " + perguntas[1]) == "n": # cabelo comprido
    vaipergunta[10] = "n"
    vaipergunta[11] = "n"
    vaipergunta[12] = "n"

if input("\n " + perguntas[2]) == "s": # meu banheiro
    vaipergunta[4] = "n"
    vaipergunta[6] = "n"
    vaipergunta[8] = "n"
    vaipergunta[9] = "n"
    vaipergunta[11] = "n"
    vaipergunta[12] = "n"

if input("\n " + perguntas[3]) == "n": # tem sabonete
    vaipergunta[4] = "n"
    marcalista[3] = "s"

if vaipergunta[4] == "s" and input("\n " + perguntas[4]) == "n":
    marcalista[3] = "s"

if input("\n " + perguntas[5]) == "n": # tem toalha
    vaipergunta[6] = "n"

if vaipergunta[6] == "s" and input("\n " + perguntas[6]) == "n":
    marcalista[5] = "s"

if input("\n " + perguntas[7]) == "n": # tem shampoo
    vaipergunta[8] = "n"
    vaipergunta[9] = "n"
    marcalista[7] = "s"

if vaipergunta[8] == "s" and input("\n " + perguntas[8]) == "s":
    vaipergunta[9] = "n"    
    
if vaipergunta[9] == "s" and input("\n " + perguntas[9]) == "s":
    marcalista[7] = "s"

if vaipergunta[10] == "s" and input("\n " + perguntas[10]) == "n": # tem condicionador
    marcalista[10] = "s"

if vaipergunta[11] == "s" and input("\n " + perguntas[11]) == "s":
    vaipergunta[12] = "n" 

if vaipergunta[12] == "s" and input("\n " + perguntas[12]) == "s":
    marcalista[10] = "s"

if input("\n " + perguntas[13]) == "n": # superficie limpa cadeira
    marcalista[13] = "s"

if input("\n " + perguntas[14]) == "n": # roupas limpas
    vaipergunta[15] = "n"
    marcalista[14] = "s"
    marcalista[15] = "s"

if vaipergunta[15] == "s" and input("\n " + perguntas[15]) == "n":
    marcalista[15] = "s"

if input("\n " + perguntas[16]) == "s": # tem chinelos
    vaipergunta[17] = "n"
    vaipergunta[18] = "n"

if vaipergunta[17] == "s" and input("\n " + perguntas[17]) == "n":
    marcalista[18] = "s"

if vaipergunta[18] == "s" and input("\n " + perguntas[18]) == "n":
    marcalista[16] = "s"
    
if input("\n " + perguntas[19]) == "n": # janelas fechada
    marcalista[19] = "s"

if input("\n " + perguntas[20]) == "s": # choque chuveiro
    marcalista[20] = "s"

if input("\n " + perguntas[21]) == "n": # alcança chuveiro
    marcalista[13] = "s"
    marcalista[21] = "s"

# Lista Resultado

print("\n -----------------------------------------------\n")
print("\n --- lembretes --- \n")
for i in range(len(lembretes)):
    if marcalista[i] == "s":
        print(lembretes[i])

########################################
######### Mostrador Depuração ##########
########################################
depuracao = 'n' ######### s/n ##########
########################################

if depuracao == "s":

# perguntas
    
    print("\n --- perguntas ---\n")
    for i in range(len(perguntas)):
        print(" N°: " + str(i) + perguntas[i])

# vaipergunta
    
    print("\n --- vaipergunta ---\n")
    for i in range(len(vaipergunta)):
        print(" N°: " + str(i) + " = " + vaipergunta[i])
        
# lembretes
        
    print("\n --- lembretes --- \n")
    for i in range(len(lembretes)):
        print(" N°: " + str(i) + " =" + lembretes[i])
    
# marcalista

    print("\n --- marcalista --- \n")
    for i in range(len(marcalista)):
        print(" N°: " + str(i) + " = " + marcalista[i])

print("\n --- Bruno SL --- \n")

# Fim # Bruno SL