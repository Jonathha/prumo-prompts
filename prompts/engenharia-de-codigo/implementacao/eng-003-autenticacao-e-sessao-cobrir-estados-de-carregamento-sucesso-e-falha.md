# ENG-003 — Autenticação e sessão: cobrir estados de carregamento, sucesso e falha

- **Área:** Engenharia de código
- **Categoria:** Implementação de funcionalidades
- **Modo:** Implementação
- **Quando usar:** Quando o pedido envolver autenticação e sessão e exigir cobrir estados de carregamento, sucesso e falha.

## Exemplo de pedido do usuário

> No fluxo de renovação de sessão depois de uma expiração, estou vendo este problema: a pessoa é enviada ao login e, depois de entrar, perde a tela protegida que tentou abrir. Quero que você represente carregamento, vazio, sucesso e falha como estados distintos. Preserve os demais comportamentos.

## Informações úteis se estiverem faltando

- Resultado desejado
- Telas ou módulos envolvidos
- Regras de negócio
- Restrições de compatibilidade

## Prompt que a IA geradora entregaria à IA programadora

```text
Você é a IA programadora que recebeu o pedido abaixo. Use apenas o repositório, arquivos, ferramentas e informações realmente disponíveis nesta conversa.

Pedido do usuário (exemplo): No fluxo de renovação de sessão depois de uma expiração, estou vendo este problema: a pessoa é enviada ao login e, depois de entrar, perde a tela protegida que tentou abrir. Quero que você represente carregamento, vazio, sucesso e falha como estados distintos. Preserve os demais comportamentos.

Objetivo específico: Trabalhar em Autenticação e sessão no contexto de renovação de sessão depois de uma expiração, com foco em cobrir estados de carregamento, sucesso e falha.

Como trabalhar:
1. Entenda o fluxo atual e os contratos envolvidos antes de editar. Implemente a mudança no ponto de menor impacto, reutilizando padrões que já existam no projeto. Preserve a experiência atual fora do comportamento pedido.
2. Implemente a mudança de forma localizada. Se o repositório não estiver acessível, peça os arquivos relevantes em vez de fingir que os leu.
3. Represente carregamento, vazio, sucesso e falha como estados distintos no escopo de Autenticação e sessão. Considere o cenário: a pessoa é enviada ao login e, depois de entrar, perde a tela protegida que tentou abrir.
4. Cada estado tem transição definida e não deixa a tela presa.
5. Preserve textos, regras, cores, contratos e comportamento não relacionados. Não faça refatorações amplas nem adicione dependências sem necessidade demonstrável.

Informações que podem ser necessárias: resultado desejado; telas ou módulos envolvidos; regras de negócio; restrições de compatibilidade. Aproveite as informações que já foram fornecidas. Pergunte apenas pelo dado que impedir uma decisão segura ou correta.

Limites de honestidade e segurança:
- Não afirme que leu arquivos, reproduziu o erro, executou testes ou mediu desempenho sem ter feito isso.
- Separe fatos observados de hipóteses; se faltar evidência, diga exatamente o que falta.
- Não exponha credenciais ou dados privados. Não execute ações destrutivas ou externas fora do pedido.
- Se não tiver acesso ao projeto, peça o trecho, arquivo ou log necessário e não invente nomes de arquivos ou APIs.

Ao terminar, informe: resultado; arquivos alterados (ou diga que nenhum foi alterado); motivo de cada mudança; verificações realmente executadas; limitações ou pontos ainda incertos. Não declare sucesso além do que foi confirmado.
```

## Critério específico de conclusão

cada estado tem transição definida e não deixa a tela presa
