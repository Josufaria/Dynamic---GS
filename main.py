import json
import os

def carregar_dados(caminho_arquivo):
    """
    Lê o arquivo JSON e retorna os dados.
    """
    if not os.path.exists(caminho_arquivo):
        print(f"Erro: Arquivo '{caminho_arquivo}' não encontrado.")
        return []
    
    with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)
        return dados

def main():
    print("--- Space Debris Tracker Iniciado ---")
    
    # Passo 1: Carregar os dados
    detritos = carregar_dados('dados.json')
    print(f"Dados carregados com sucesso: {len(detritos)} registros encontrados.")

if __name__ == "__main__":
    main()
