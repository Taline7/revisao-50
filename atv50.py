# Leia o nome do aluno e três notas (0–10). Calcule a média aritmética e mostre:
# “Aprovado” (média ≥ 7.0), “Recuperação” (5.0–6.9) ou “Reprovado” (< 5.0).
# Exiba: Nome: <nome> | Média: X.Y | Situação: <...>.

aluno = str(input("Digite o nome do aluno: "))

nota1 = float(input("Digite a nota1: "))
nota2 =float(input("Digite a nota2: "))
nota3 = float(input("Digite a nota3: "))

notas = nota1, nota2, nota3
soma = sum(notas)
media = soma / len(notas)

if media >= 7:
 print(f"Seu nome é: {aluno}, a média é: {media}, situação: aprovado!")
elif media >= 5.0 and media <= 6.9:
 print(f"Seu nome é: {aluno}, a média é: {media}, situação: recuperação!")
else:
 print(f"Seu nome é: {aluno}, a média é: {media}, situação: reprovado!")


 