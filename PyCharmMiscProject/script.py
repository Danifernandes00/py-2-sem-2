def dados(x):
    # Coleta as notas das CPs
    nota1 = float(input("Digite a sua primeira nota da CP1: "))
    nota2 = float(input("Digite a sua nota da CP2: "))
    nota3 = float(input("Digite a sua nota da CP3: "))
    gs = float(input('Qual sua nota da GS do semestre? '))
    sp1 = float(input('Nota da Sprint 1: '))

    def menor_cp(nota1, nota2, nota3):
        # Encontra a menor nota entre as três
        if nota1 < nota2 and nota1 < nota3:
            return nota1
        elif nota2 < nota1 and nota2 < nota3:
            return nota2
        else:
            return nota3

    menor = menor_cp(nota1, nota2, nota3)

    soma_duas_maiores = nota1 + nota2 + nota3 - menor
    media_duas_maiores = (soma_duas_maiores / 2) * 0.2

    if x == 1:
        nota_sps = sp1 * 0.6
    else:  # Segundo semestre
        # No segundo semestre tem SP1 e SP2
        sp2 = float(input('Digite a nota SP2: '))
        nota_sps = ((sp1 + sp2) / 2) * 0.6

    # Calcula nota da GS (20% da nota)
    nota_gs = gs * 0.2

    # Calcula nota final do semestre
    nota_final = media_duas_maiores + nota_sps + nota_gs

    return nota_final


# Calculando as notas dos dois semestres
print("--- Primeiro Semestre ---")
nota_semestre1 = dados(1)
print(f"Nota final do primeiro semestre: {nota_semestre1:.1f}")

print("\n--- Segundo Semestre ---")
nota_semestre2 = dados(2)
print(f"Nota final do segundo semestre: {nota_semestre2:.1f}")

# Calcula média final e verifica se passou
media_final = (nota_semestre1 + nota_semestre2) / 2
print(f"\nMédia final do ano: {media_final:.1f}")

if media_final >= 6.0:
    print("Parabéns! Você passou!")
elif 4.0 <= media_final < 6.0:
    print("Você ficou de exame:")
elif media_final < 4.0:
    print("Você reprovou!")