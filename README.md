# 🛰️ Space Debris Tracker — Monitoramento de Detritos Espaciais

**Global Solution | Dynamic Programming (2ESPY)**  
**Professor:** Paulo Viníccius Vieira

---

## 👥 Integrantes da Equipe

| Nome                   | RM      |
|------------------------|---------|
| Josué Faria da Silva   | 563819  |
| Sofia Bomeny           | 563270  |
| Vitor Bugallo          | 562208  |

---

## 🌌 O Problema — Ecossistema Espacial

Com o avanço da economia espacial e o lançamento massivo de satélites (Starlink, OneWeb, etc.), o espaço orbital da Terra está cada vez mais congestionado. Existem hoje mais de **27.000 detritos espaciais rastreados** em órbita — pedaços de foguetes, satélites desativados e fragmentos de colisões. Esses objetos viajam a mais de 28.000 km/h e representam um risco crítico para novas missões e para a Estação Espacial Internacional (ISS).

Este projeto desenvolve um **Sistema de Monitoramento de Detritos Espaciais** que simula o recebimento e processamento de telemetrias de radar, alertando para objetos de alto risco e permitindo consulta rápida por identificador.

---

## 🧠 Lógica de Resolução

### 1. Carregamento de Dados (`dados.json`)
Os dados são lidos a partir de um arquivo JSON externo com **32 registros** de detritos reais ou baseados em objetos rastreados. Cada registro contém:
- `id`: Identificador único (inteiro, ordenado crescentemente)
- `nome`: Nome do detrito ou satélite
- `tipo`: Satélite inativo, Fragmento ou Corpo de foguete
- `risco_colisao`: Baixo, Médio ou Alto
- `altitude_km`: Altitude orbital em quilômetros

### 2. Estrutura de Dados: Fila (Queue) — FIFO
Os dados lidos do arquivo são **enfileirados** numa estrutura `FilaDetritos`, que implementa o padrão **FIFO (First-In, First-Out)** — o primeiro detrito detectado é o primeiro a ser analisado. Isso simula como um radar de monitoramento real operaria: processando alertas em ordem cronológica de detecção.

```
Radar detecta → Enfileira → Desenfileira → Analisa risco → Exibe alerta
```

### 3. Busca Binária com Recursividade
Quando há um alerta específico sobre um detrito (ex: da NASA ou ESA), o sistema utiliza **Busca Binária Recursiva** para localizá-lo na base de dados de forma eficiente.

- A lista já está ordenada por `id`, pré-requisito para a busca binária.
- A função `busca_binaria_recursiva(lista, id_alvo, inicio, fim)` divide o problema ao meio a cada chamada recursiva.
- Complexidade: **O(log n)** — muito mais rápido que uma busca linear O(n) para grandes bases de dados.

```
[inicio=0, fim=31] → meio=15
  ↳ id[15] > alvo → [inicio=0, fim=14] → meio=7
       ↳ id[7] == alvo → ENCONTRADO!
```

### 4. Modularização
Todo o código está encapsulado em funções (`def`), separando responsabilidades:

| Função                       | Responsabilidade                              |
|------------------------------|-----------------------------------------------|
| `carregar_dados()`           | Lê e retorna os dados do arquivo JSON         |
| `processar_telemetrias()`    | Gerencia a Fila e processa os detritos        |
| `busca_binaria_recursiva()`  | Busca recursiva por ID na lista ordenada      |
| `buscar_detrito_interface()` | Interface terminal para o usuário buscar      |
| `listar_todos_detritos()`    | Exibe todos os detritos em formato de tabela  |
| `exibir_menu()`              | Exibe o menu principal                        |
| `main()`                     | Ponto de entrada — orquestra o sistema        |

---

## 🚀 Como Executar

**Pré-requisito:** Python 3.8 ou superior instalado.

```bash
# Clone o repositório
git clone https://github.com/Josufaria/Dynamic---GS.git

# Entre na pasta
cd Dynamic---GS

# Execute o sistema
python main.py
```

---

## 📂 Estrutura do Projeto

```
Dynamic---GS/
├── main.py        # Código principal do sistema
├── dados.json     # Base de dados com 32 registros de detritos
└── README.md      # Documentação do projeto
```

---

## 🎯 Requisitos Técnicos Atendidos

| Requisito                               | Status |
|-----------------------------------------|--------|
| Problema alinhado à Indústria Espacial  | ✅     |
| Dados carregados de arquivo externo     | ✅     |
| Mínimo de 30 registros (temos 32)       | ✅     |
| Estrutura de Fila (Queue) implementada  | ✅     |
| Busca Binária implementada              | ✅     |
| Recursividade aplicada                  | ✅     |
| Código encapsulado em funções (`def`)   | ✅     |
| Repositório no GitHub com commits       | ✅     |

---

## 🔗 Conexão com ODS da ONU

- **ODS 9** – Indústria, inovação e infraestrutura (tecnologia de monitoramento espacial)
- **ODS 11** – Cidades e comunidades sustentáveis (proteção de satélites que prestam serviços essenciais)
- **ODS 13** – Ação contra a mudança do clima (satélites de monitoramento climático dependem de órbita livre de detritos)
