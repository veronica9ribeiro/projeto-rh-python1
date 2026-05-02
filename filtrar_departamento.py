import csv

def filtrar_por_departamento(arquivo, departamento):
    resultado = []

    with open(arquivo, "r", encoding="utf-8") as f:
        leitor = csv.DictReader(f)

        for linha in leitor:
            if linha["departamento"] == departamento:
                resultado.append(linha)

    return  resultado


depto = input("Digite o departamento:")
funcionarios = filtrar_por_departamento("dados/funcionarios.csv", depto)

if funcionarios:
    print(f"\n{len(funcionarios)} funcionário (s) encontrado (s) em {depto}:\n ")
    for p in funcionarios:
        print(f"[{p['matricula']}] {p['nome']} -R$ {float(p['salario']):.2f}")

else:

    print("Nenhum funcionário nesse departamento.")

    