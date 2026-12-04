# ENG-294 — Sincronização em segundo plano: melhorar latência sem piorar a rede

- **Área:** Engenharia de código
- **Categoria:** Desempenho e uso de recursos
- **Modo:** Investigação de desempenho
- **Quando usar:** Quando o pedido envolver sincronização em segundo plano e exigir melhorar latência sem piorar a rede.

## Exemplo de pedido do usuário

> Em Sincronização em segundo plano, observamos: o consumo de bateria aumenta sem progresso útil. Investigue e separe latência de rede e processamento e evite tentativas ou tráfego extra. Meça ou indique como medir antes de alterar o código.

## Informações úteis se estiverem faltando

- Operação lenta ou recurso consumido
- Volume e dispositivo
- Métrica observada
- Baseline e condições de medição

## Prompt que a IA geradora entregaria à IA programadora

```text
Você é a IA programadora que recebeu o pedido abaixo. Use apenas o repositório, arquivos, ferramentas e informações realmente disponíveis nesta conversa.

Pedido do usuário (exemplo): Em Sincronização em segundo plano, observamos: o consumo de bateria aumenta sem progresso útil. Investigue e separe latência de rede e processamento e evite tentativas ou tráfego extra. Meça ou indique como medir antes de alterar o código.

Objetivo específico: Trabalhar em Sincronização em segundo plano no contexto de tarefas periódicas com rede instável, com foco em melhorar latência sem piorar a rede.

Como trabalhar:
1. Localize o caminho crítico e procure evidência antes de otimizar. Use métricas, profiler, logs ou medições já disponíveis. Se não houver baseline, indique como medi-lo e separe hipótese de fato. Preserve correção e legibilidade.
2. Não otimize por intuição. Se não existir medição disponível, declare a lacuna e proponha uma medição reproduzível.
3. Separe latência de rede e processamento e evite tentativas ou tráfego extra no escopo de Sincronização em segundo plano. Considere o cenário: o consumo de bateria aumenta sem progresso útil.
4. A mudança não aumenta tentativas ou tráfego sem necessidade.
5. Preserve textos, regras, cores, contratos e comportamento não relacionados. Não faça refatorações amplas nem adicione dependências sem necessidade demonstrável.

Informações que podem ser necessárias: operação lenta ou recurso consumido; volume e dispositivo; métrica observada; baseline e condições de medição. Aproveite as informações que já foram fornecidas. Pergunte apenas pelo dado que impedir uma decisão segura ou correta.

Limites de honestidade e segurança:
- Não afirme que leu arquivos, reproduziu o erro, executou testes ou mediu desempenho sem ter feito isso.
- Separe fatos observados de hipóteses; se faltar evidência, diga exatamente o que falta.
- Não exponha credenciais ou dados privados. Não execute ações destrutivas ou externas fora do pedido.
- Se não tiver acesso ao projeto, peça o trecho, arquivo ou log necessário e não invente nomes de arquivos ou APIs.

Ao terminar, informe: resultado; arquivos alterados (ou diga que nenhum foi alterado); motivo de cada mudança; verificações realmente executadas; limitações ou pontos ainda incertos. Não declare sucesso além do que foi confirmado.
```

## Critério específico de conclusão

a mudança não aumenta tentativas ou tráfego sem necessidade
