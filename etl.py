import pandas as pd


#extract
def extract(caminho_csv):
    """
    Lê os dados brutos a partir de um arquivo CSV.
    """
    df = pd.read_csv(caminho_csv)
    return df


#transform
def transform(df):
    """
    Cria uma mensagem personalizada para cada usuário.
    """
    df = df.copy()

    df["mensagem"] = df["nome"].apply(
        lambda nome: f"Olá {nome}, obrigado por ser cliente do nosso banco!"
    )

    return df


#load
def load(df, caminho_saida):
    """
    Salva o resultado final em um novo arquivo CSV.
    """
    df.to_csv(caminho_saida, index=False)


#pipeline
def main():
    caminho_entrada = "data/input.csv"
    caminho_saida = "data/output.csv"

    dados_brutos = extract(caminho_entrada)
    dados_transformados = transform(dados_brutos)
    load(dados_transformados, caminho_saida)

    print("Pipeline ETL executado com sucesso!")


if __name__ == "__main__":
    main()
