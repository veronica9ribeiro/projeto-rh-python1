# projeto-rh-python1

# Projeto M2 — Manipulação de dados de RH

Projeto prático do módulo M2 do Roadmap Python RH — Saint-Gobain.  
Consolida múltiplas planilhas de RH em um relatório único formatado, usando `pandas` para manipulação de dados e `openpyxl` para formatação do Excel.

---

## Funcionalidades

- Leitura de múltiplas planilhas `.xlsx` com `pandas`
- Limpeza de dados: remoção de duplicatas, tratamento de nulos
- Consolidação de abas/arquivos em um único DataFrame
- Agrupamentos e resumos com `groupby`
- Merge de tabelas (ex: colaboradores + cargos + departamentos)
- Exportação de relatório `.xlsx` formatado com `openpyxl`

---

## Tecnologias

| Biblioteca | Uso |
|---|---|
| `pandas` | Leitura, limpeza, merge e agrupamento de dados |
| `openpyxl` | Formatação do relatório Excel (estilos, largura de colunas) |

---

## Estrutura

```
projeto-rh-python2/
├── Projeto_M2_Manipulacao_de_dados_RH.py   # script principal
├── dados/                                   # planilhas de entrada
│   └── colaboradores.xlsx
├── relatorio_consolidado.xlsx               # relatório de saída
└── README.md
```

---

## Como usar

**1. Instalar dependências**
```bash
pip install pandas openpyxl
```

**2. Rodar o script**
```bash
python Projeto_M2_Manipulacao_de_dados_RH.py
```

---

## Operações pandas utilizadas

| Operação | Método |
|---|---|
| Ler Excel | `pd.read_excel()` |
| Remover duplicatas | `df.drop_duplicates()` |
| Tratar nulos | `df.fillna()` / `df.dropna()` |
| Combinar tabelas | `pd.merge()` |
| Agrupar e resumir | `df.groupby()` |
| Exportar Excel | `df.to_excel()` |

---

## Contexto

Módulo M2 do Roadmap Python RH — Saint-Gobain.  
Módulo anterior: M1 (base mínima Python).  
Próximo: M3 (datas e fusos com `datetime` e `pytz`).

