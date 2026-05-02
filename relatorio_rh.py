import pandas as pd 

def gerar_relatorio(arquivo_entrada, arquivo_saida):
    df = pd.read_csv(arquivo_entrada)

    media = df.groupby("departamento")["salario"].mean().reset_index()
    media.columns = ["departamento", "media_salarial"]
    media["media_salarial"] = media["media_salarial"].round(2)


    with pd.ExcelWriter(arquivo_saida, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Funcionários", index=False)
        media.to_excel(writer, sheet_name="Média por Depto", index=False)


    print(f"Relatório gerado:{arquivo_saida}")
    print(f"\nMédia salarial por departamento:")
    print(media.to_string(index=False))


gerar_relatorio("dados/funcionarios.csv", "dados/relatorios_rh.xlsx")
