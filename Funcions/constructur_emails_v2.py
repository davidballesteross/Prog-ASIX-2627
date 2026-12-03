def construir_mail(nom, cognom, domini):
    mail = nom + cognom + "@" + domini
    mail = mail.lower()
    return mail

nom = input("Nom: ")
cognom = input("Cognom: ")
domini = input("Domini: ")

resultat = construir_mail(nom, cognom, domini)
print("e-mail:", resultat)