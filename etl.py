import pandas as pd


def main():
    df = pd.read_csv("vendas_5000_linhas.csv")

    print(df.head(10))
    print(df.info())
    print(df.dtypes)
    print(df.columns)
    print(df.duplicated().sum())

    cols_cat = [
        "cliente", "loja", "produto", "categoria",
        "cidade", "estado", "regiao", "forma_pagamento"
    ]

    df[cols_cat] = df[cols_cat].astype("string")

    df["data_venda"] = pd.to_datetime(df["data_venda"], errors="coerce")
    df["regiao"] = df["regiao"].str.title()

    df["total_venda"] = df["preco_unitario"] * df["quantidade"]

    def classificar_imposto(categoria):
        if categoria == "Acessórios":
            return 0.10
        elif categoria == "Eletrônicos":
            return 0.075
        else:
            return 0.05

    df["imposto_porcentagem"] = df["categoria"].apply(classificar_imposto)
    df["imposto_pago"] = (df["total_venda"] * df["imposto_porcentagem"]).round(2)

    print(df.head(10))

    def classificar_pagamento(forma_pagamento):
        if forma_pagamento in ["Crédito", "Débito"]:
            return 0.05
        elif forma_pagamento == "Boleto":
            return 0.025
        elif forma_pagamento == "Pix":
            return 0
        else:
            return 0

    df["taxa_pagamento_porcentagem"] = df["forma_pagamento"].apply(classificar_pagamento)
    df["taxa_pagamento_pago"] = (df["total_venda"] * df["taxa_pagamento_porcentagem"]).round(2)

    df["custo_produtos"] = df["quantidade"] * df["custo_unitario"]
    df["custo_venda"] = df["custo_produtos"] + df["imposto_pago"] + df["taxa_pagamento_pago"]
    df["lucro_venda"] = df["total_venda"] - df["custo_venda"]

    print(df.head(10))
    print(df.info())
    print(df[[
        "total_venda",
        "imposto_pago",
        "taxa_pagamento_pago",
        "custo_venda",
        "lucro_venda"
    ]].describe())

    df.to_csv("vendas_5000_linhas_tratado.csv", index=False)

    return df


if __name__ == "__main__":
    main()