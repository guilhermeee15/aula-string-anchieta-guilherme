idade = int(input(" Dgite a idade? :"))
if idade >= 18:
    tem_carteira =  input(" Tem carteira?(s/n):")
    if tem_carteira =="s":
        print("Pode dirigir ")
    else:
        print("Precisa tirar a carteira")
else:
    print("Ainda não pode dirigir")
    
