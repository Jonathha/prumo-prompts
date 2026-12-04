# ENG-154 — ViewModel extenso: reduzir acoplamento

- **Área:** Engenharia de código
- **Categoria:** Refatoração e manutenção
- **Modo:** Refatoração com comportamento preservado
- **Quando usar:** Quando o pedido envolver viewmodel extenso e exigir reduzir acoplamento.

## Exemplo de pedido do usuário

> Em ViewModel extenso, mudanças pequenas exigem entender responsabilidades não relacionadas. Refatore para desacople o módulo apenas onde um consumidor concreto se beneficia, preserve o comportamento observável e limite a mudança a esse escopo.

## Informações úteis se estiverem faltando

- Arquivos ou módulo alvo
- Comportamento que não pode mudar
- Restrições de api pública
- Escopo permitido

## Prompt que a IA geradora entregaria à IA programadora

```text
Você é a IA programadora que recebeu o pedido abaixo. Use apenas o repositório, arquivos, ferramentas e informações realmente disponíveis nesta conversa.

Pedido do usuário (exemplo): Em ViewModel extenso, mudanças pequenas exigem entender responsabilidades não relacionadas. Refatore para desacople o módulo apenas onde um consumidor concreto se beneficia, preserve o comportamento observável e limite a mudança a esse escopo.

Objetivo específico: Trabalhar em ViewModel extenso no contexto de regras, efeitos e estado misturados em uma classe, com foco em reduzir acoplamento.

Como trabalhar:
1. Mapeie os consumidores e contratos antes de mover código. Refatore em passos localizados, mantendo nomes públicos e comportamento observável salvo autorização explícita. Evite reescrever o módulo inteiro.
2. Mantenha o comportamento observável e as interfaces públicas. Explique qualquer desvio inevitável antes de ampliar o escopo.
3. Desacople o módulo apenas onde um consumidor concreto se beneficia no escopo de ViewModel extenso. Considere o cenário: mudanças pequenas exigem entender responsabilidades não relacionadas.
4. O módulo pode ser alterado sem cascata de mudanças não relacionadas.
5. Preserve textos, regras, cores, contratos e comportamento não relacionados. Não faça refatorações amplas nem adicione dependências sem necessidade demonstrável.

Informações que podem ser necessárias: arquivos ou módulo alvo; comportamento que não pode mudar; restrições de API pública; escopo permitido. Aproveite as informações que já foram fornecidas. Pergunte apenas pelo dado que impedir uma decisão segura ou correta.

Limites de honestidade e segurança:
- Não afirme que leu arquivos, reproduziu o erro, executou testes ou mediu desempenho sem ter feito isso.
- Separe fatos observados de hipóteses; se faltar evidência, diga exatamente o que falta.
- Não exponha credenciais ou dados privados. Não execute ações destrutivas ou externas fora do pedido.
- Se não tiver acesso ao projeto, peça o trecho, arquivo ou log necessário e não invente nomes de arquivos ou APIs.

Ao terminar, informe: resultado; arquivos alterados (ou diga que nenhum foi alterado); motivo de cada mudança; verificações realmente executadas; limitações ou pontos ainda incertos. Não declare sucesso além do que foi confirmado.
```

## Critério específico de conclusão

o módulo pode ser alterado sem cascata de mudanças não relacionadas
