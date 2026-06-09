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

def busca_binaria_recursiva(lista_detritos, id_alvo, inicio, fim):
    """
    Realiza uma busca binária utilizando recursividade para encontrar
    um detrito pelo seu ID.
    (Presume-se que a lista esteja ordenada por ID)
    """
    if inicio > fim:
        return None
        
    meio = (inicio + fim) // 2
    detrito_meio = lista_detritos[meio]
    
    if detrito_meio['id'] == id_alvo:
        return detrito_meio
    elif detrito_meio['id'] > id_alvo:
        # Busca na metade inferior
        return busca_binaria_recursiva(lista_detritos, id_alvo, inicio, meio - 1)
    else:
        # Busca na metade superior
        return busca_binaria_recursiva(lista_detritos, id_alvo, meio + 1, fim)

def buscar_detrito_interface(detritos):
    """
    Interface simples para realizar a busca no terminal.
    """
    print("\n--- Busca de Detritos ---")
    try:
        id_busca = int(input("Digite o ID do detrito para buscar (ou 0 para sair): "))
        if id_busca == 0:
            return False
            
        resultado = busca_binaria_recursiva(detritos, id_busca, 0, len(detritos) - 1)
        if resultado:
            print(f"\n[ENCONTRADO] Detrito: {resultado['nome']}")
            print(f"  Tipo: {resultado['tipo']}")
            print(f"  Altitude: {resultado['altitude_km']} km")
            print(f"  Risco de Colisão: {resultado['risco_colisao']}")
        else:
            print(f"\n[ERRO] Nenhum detrito encontrado com o ID {id_busca}.")
            
    except ValueError:
        print("\n[ERRO] Por favor, digite um número inteiro válido.")
        
    return True

def main():
    print("--- Space Debris Tracker Iniciado ---")
    
    # Passo 1: Carregar os dados
    detritos = carregar_dados('dados.json')
    if not detritos:
        return
        
    print(f"Dados carregados com sucesso: {len(detritos)} registros encontrados.")
    
    # Passo 2: Processar via Fila
    detritos_processados = processar_telemetrias(detritos)
    
    # Passo 3: Buscar detritos (Busca Binária Recursiva)
    continuar = True
    while continuar:
        continuar = buscar_detrito_interface(detritos)

if __name__ == "__main__":
    main()
