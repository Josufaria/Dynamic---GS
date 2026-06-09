import json
import os

class FilaDetritos:
    def __init__(self):
        self.itens = []
    
    def esta_vazia(self):
        return len(self.itens) == 0
    
    def enfileirar(self, item):
        self.itens.append(item)
        
    def desenfileirar(self):
        if not self.esta_vazia():
            return self.itens.pop(0) # Remove e retorna o primeiro item (FIFO)
        return None
        
    def tamanho(self):
        return len(self.itens)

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

def processar_telemetrias(dados):
    """
    Coloca os dados na fila e os processa sequencialmente.
    """
    fila = FilaDetritos()
    
    # Enfileirando os dados
    for detrito in dados:
        fila.enfileirar(detrito)
        
    print(f"\n[{fila.tamanho()} detritos enfileirados para processamento]")
    
    processados = []
    while not fila.esta_vazia():
        item = fila.desenfileirar()
        # Simula o processamento do risco de colisão
        if item['risco_colisao'] == 'Alto':
            print(f"[ALERTA CRÍTICO] Detrito {item['nome']} (ID {item['id']}) - Risco Alto!")
        
        processados.append(item)
        
    print("\n[Processamento da Fila Concluído]")
    return processados

def main():
    print("--- Space Debris Tracker Iniciado ---")
    
    # Passo 1: Carregar os dados
    detritos = carregar_dados('dados.json')
    if not detritos:
        return
        
    print(f"Dados carregados com sucesso: {len(detritos)} registros encontrados.")
    
    # Passo 2: Processar via Fila
    detritos_processados = processar_telemetrias(detritos)

if __name__ == "__main__":
    main()
