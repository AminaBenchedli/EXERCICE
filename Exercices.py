# Exercice 1


a = float(input("Entrez le premier nombre : "))
b = float(input("Entrez le deuxième nombre : "))


op = input("Entrez une opération (+, -, *, /) : ")


if op == "+":
    print("Résultat :", a + b)

elif op == "-":
    print("Résultat :", a - b)

elif op == "*":
    print("Résultat :", a * b)

elif op == "/":
    if b == 0:
        print("Erreur : division par zéro")
    else:
        print("Résultat :", a / b)

else:
    print("Opération invalide")


# Exercice 2
N = int(input("Entrez un nombre positif : "))

somme = 0

for i in range(1, N + 1):
    somme = somme + i

print("La somme est :", somme)


# Exercice 3
phrase = input("Entrez une phrase : ")

voyelles = 0
consonnes = 0

for lettre in phrase.lower():
    if lettre in "aeiouy":
        voyelles = voyelles + 1
    elif lettre.isalpha():
        consonnes = consonnes + 1

print("Voyelles :", voyelles)
print("Consonnes :", consonnes)
