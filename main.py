import json
import os

# ============================================================
# Estrutura de Dados: Fila (Queue) - Padrão FIFO
# ============================================================
class FilaDetritos:
    """
    Fila para gerenciar os alertas de detritos espaciais
    detectados pelos radares de monitoramento.
    Segue o padrão FIFO (First-In, First-Out).
    """
    def __init__(self):
        self.itens = []

    def esta_vazia(self):
        """Retorna True se a fila estiver vazia."""
        return len(self.itens) == 0

    def enfileirar(self, item):
        """Adiciona um item ao final da fila."""
        self.itens.append(item)

    def desenfileirar(self):
        """Remove e retorna o primeiro item da fila (FIFO)."""
        if not self.esta_vazia():
            return self.itens.pop(0)
        return None

    def tamanho(self):
        """Retorna o número de itens na fila."""
        return len(self.itens)

# ============================================================
# Manipulação de Dados
# ============================================================
def carregar_dados(caminho_arquivo):
    """
    Lê o arquivo JSON e retorna os dados carregados.
    """
    if not os.path.exists(caminho_arquivo):
        print(f"  [ERRO] Arquivo '{caminho_arquivo}' não encontrado.")
        return []
    with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)
    return dados

# ============================================================
# Processamento via Fila
# ============================================================
def processar_telemetrias(dados):
    """
    Enfileira todos os registros de detritos detectados e
    os processa sequencialmente, exibindo alertas para
    itens com risco de colisão Alto.
    """
    fila = FilaDetritos()

    print(f"\n  Enfileirando {len(dados)} registros de telemetria...")
    for detrito in dados:
        fila.enfileirar(detrito)

    print(f"  [{fila.tamanho()} detritos na fila] Iniciando processamento...\n")
    print(f"  {'ID':<6} {'Nome':<30} {'Risco':<10} {'Altitude (km)'}")
    print(f"  {'-'*60}")

    processados = []
    while not fila.esta_vazia():
        item = fila.desenfileirar()
        risco = item['risco_colisao']
        prefixo = "  [!]" if risco == 'Alto' else "   > "
        print(f"{prefixo} {item['id']:<5} {item['nome']:<30} {risco:<10} {item['altitude_km']} km")
        processados.append(item)

    print(f"\n  [OK] Processamento concluído. {len(processados)} detritos analisados.")
    return processados

# ============================================================
# Algoritmo de Busca Binária com Recursividade
# ============================================================
def busca_binaria_recursiva(lista_detritos, id_alvo, inicio, fim):
    """
    Realiza uma busca binária utilizando RECURSIVIDADE para encontrar
    um detrito pelo seu ID na lista ordenada.

    Args:
        lista_detritos (list): Lista de dicionários ordenada por ID.
        id_alvo (int):         O ID do detrito a ser buscado.
        inicio (int):          Índice inicial do intervalo de busca.
        fim (int):             Índice final do intervalo de busca.

    Returns:
        dict | None: O dicionário do detrito encontrado, ou None.
    """
    # Caso base: intervalo inválido — elemento não existe
    if inicio > fim:
        return None

    meio = (inicio + fim) // 2
    detrito_meio = lista_detritos[meio]

    if detrito_meio['id'] == id_alvo:
        return detrito_meio
    elif detrito_meio['id'] > id_alvo:
        # Busca recursiva na metade inferior
        return busca_binaria_recursiva(lista_detritos, id_alvo, inicio, meio - 1)
    else:
        # Busca recursiva na metade superior
        return busca_binaria_recursiva(lista_detritos, id_alvo, meio + 1, fim)

# ============================================================
# Interface de Busca
# ============================================================
def buscar_detrito_interface(detritos):
    """
    Permite ao usuário buscar um detrito pelo ID,
    utilizando a busca binária recursiva.
    Retorna False quando o usuário quer sair.
    """
    print("\n  --- Busca por ID de Detrito ---")
    try:
        entrada = input("  Digite o ID do detrito (ou 0 para voltar ao menu): ").strip()
        id_busca = int(entrada)

        if id_busca == 0:
            return False

        resultado = busca_binaria_recursiva(detritos, id_busca, 0, len(detritos) - 1)

        if resultado:
            print(f"\n  [ENCONTRADO]")
            print(f"  {'Nome':<20}: {resultado['nome']}")
            print(f"  {'Tipo':<20}: {resultado['tipo']}")
            print(f"  {'Altitude':<20}: {resultado['altitude_km']} km")
            print(f"  {'Risco de Colisao':<20}: {resultado['risco_colisao']}")
        else:
            print(f"\n  [NAO ENCONTRADO] Nenhum detrito com ID {id_busca}.")

    except ValueError:
        print("\n  [ERRO] Entrada invalida. Por favor, digite um numero inteiro.")

    return True

# ============================================================
# Exibição da lista completa
# ============================================================
def listar_todos_detritos(detritos):
    """
    Exibe todos os detritos carregados na base de dados.
    """
    print(f"\n  {'ID':<6} {'Nome':<30} {'Tipo':<25} {'Risco':<10} {'Altitude (km)'}")
    print(f"  {'-'*85}")
    for d in detritos:
        print(f"  {d['id']:<6} {d['nome']:<30} {d['tipo']:<25} {d['risco_colisao']:<10} {d['altitude_km']}")
    print(f"\n  Total: {len(detritos)} detritos na base de dados.")

# ============================================================
# Menu Principal
# ============================================================
def exibir_menu():
    """Exibe o menu principal do sistema."""
    print("\n" + "="*55)
    print("  SPACE DEBRIS TRACKER - Sistema de Monitoramento")
    print("="*55)
    print("  [1] Processar Telemetrias (Fila de Detritos)")
    print("  [2] Buscar Detrito por ID (Busca Binaria Recursiva)")
    print("  [3] Listar Todos os Detritos")
    print("  [0] Sair")
    print("="*55)

def main():
    """
    Funcao principal que orquestra o sistema.
    """
    print("\n" + "="*55)
    print("   Bem-vindo ao Space Debris Tracker v1.0")
    print("   Integrantes:")
    print("     - Josue Faria da Silva   (RM 563819)")
    print("     - Sofia Bomeny           (RM 563270)")
    print("     - Vitor Bugallo          (RM 562208)")
    print("="*55)

    # Carregando dados do arquivo JSON
    print("\n  Carregando base de dados...")
    detritos = carregar_dados('dados.json')
    if not detritos:
        print("  Nao foi possivel carregar os dados. Encerrando.")
        return

    print(f"  [{len(detritos)} registros carregados com sucesso]")

    # Loop do menu
    while True:
        exibir_menu()
        opcao = input("  Escolha uma opcao: ").strip()

        if opcao == '1':
            processar_telemetrias(detritos)
        elif opcao == '2':
            continuar = True
            while continuar:
                continuar = buscar_detrito_interface(detritos)
        elif opcao == '3':
            listar_todos_detritos(detritos)
        elif opcao == '0':
            print("\n  Encerrando o Space Debris Tracker. Ate logo!\n")
            break
        else:
            print("\n  [ERRO] Opcao invalida. Tente novamente.")

if __name__ == "__main__":
    main()
