# Global Solution - Indústria Espacial: Space Debris Tracker

**Disciplina:** Dynamic Programming
**Professor:** Paulo Viníccius Vieira

### Integrantes da Equipe
- Josué Faria da Silva - RM 563819
- Sofia Bomeny - RM 563270
- Vitor Bugallo - RM 562208

---

## O Problema (Ecossistema Espacial)
A economia espacial está em rápida expansão, com o lançamento contínuo de satélites para monitoramento climático, comunicações, agronegócio, entre outros. Porém, o espaço orbital da Terra está cada vez mais congestionado. Os **Detritos Espaciais** (pedaços de foguetes, satélites desativados e fragmentos de colisões) representam um risco crítico e constante para novas missões e para a Estação Espacial Internacional (ISS).

## A Solução Proposta
Este projeto desenvolve um **Sistema de Monitoramento de Detritos Espaciais (Space Debris Tracker)**. O sistema é capaz de:
1. **Carregar Dados:** Ler uma base de dados JSON (`dados.json`) simulando as telemetrias de radares de monitoramento espacial. Cada registro representa um detrito detectado.
2. **Processar em Fila (Queue):** Garantir que os dados de telemetria mais antigos (detectados primeiro) sejam os primeiros a serem processados e analisados pelo nosso sistema (First-In, First-Out - FIFO), simulando a triagem de riscos de colisão.
3. **Busca Rápida por ID (Binary Search):** Em caso de um alerta iminente emitido pela agência espacial sobre um determinado detrito, o sistema utiliza a Busca Binária (com Recursividade) para encontrar rapidamente e com eficiência os dados do objeto suspeito na base ordenada.

## Como a Lógica foi Implementada
- **Estrutura de Fila (Queue):** Utilizamos uma lista em Python com o método `pop(0)` para gerenciar os alertas contínuos de detritos.
- **Busca Binária Recursiva:** Dividimos o problema ao meio repetidas vezes até encontrar o ID desejado de forma muito mais rápida que uma busca linear, demonstrando alta eficiência computacional. O método chama a si mesmo (`recursividade`) ajustando os índices de início e fim.
- **Modularização:** Toda a lógica foi devidamente separada em métodos, como `carregar_dados`, `adicionar_a_fila`, `processar_fila` e `busca_binaria_recursiva`, facilitando a manutenção e a legibilidade do código.
