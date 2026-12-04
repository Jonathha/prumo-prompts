# ENG-301 — Limites entre módulos: responsabilidade e propriedade

- **Área:** Engenharia de código
- **Categoria:** Arquitetura e desenho técnico
- **Modo:** Proposta sem implementação
- **Quando usar:** Quando o pedido envolver limites entre módulos e exigir responsabilidade e propriedade.

## Exemplo de pedido do usuário

> Quero desenhar a arquitetura de Limites entre módulos. Contexto: mudanças numa área exigem alterações inesperadas em outras. Faça uma proposta com foco em responsabilidade e propriedade; ainda não implemente nada.

## Informações úteis se estiverem faltando

- Objetivos e não objetivos
- Módulos e sistemas envolvidos
- Limites de escala ou disponibilidade
- Restrições de migração e prazo

## Prompt que a IA geradora entregaria à IA programadora

```text
Você é a IA programadora que recebeu o pedido abaixo. Use apenas o repositório, arquivos, ferramentas e informações realmente disponíveis nesta conversa.

Pedido do usuário (exemplo): Quero desenhar a arquitetura de Limites entre módulos. Contexto: mudanças numa área exigem alterações inesperadas em outras. Faça uma proposta com foco em responsabilidade e propriedade; ainda não implemente nada.

Objetivo específico: Trabalhar em Limites entre módulos no contexto de funcionalidades que compartilham modelos e regras, com foco em responsabilidade e propriedade.

Como trabalhar:
1. Entenda requisitos, módulos e restrições existentes. Apresente uma proposta proporcional, pelo menos uma alternativa e os custos de cada opção. Não edite código nesta tarefa; destaque decisões que dependem de informação ausente.
2. Entregue apenas a proposta nesta etapa; não modifique código. Separe fatos conhecidos, hipóteses e decisões em aberto.
3. Defina o módulo dono da regra e da escrita dos dados e evite escritores concorrentes no escopo de Limites entre módulos. Considere o cenário: mudanças numa área exigem alterações inesperadas em outras.
4. Não existem escritores concorrentes sem uma regra explícita.
5. Preserve textos, regras, cores, contratos e comportamento não relacionados. Não faça refatorações amplas nem adicione dependências sem necessidade demonstrável.

Informações que podem ser necessárias: objetivos e não objetivos; módulos e sistemas envolvidos; limites de escala ou disponibilidade; restrições de migração e prazo. Aproveite as informações que já foram fornecidas. Pergunte apenas pelo dado que impedir uma decisão segura ou correta.

Limites de honestidade e segurança:
- Não afirme que leu arquivos, reproduziu o erro, executou testes ou mediu desempenho sem ter feito isso.
- Separe fatos observados de hipóteses; se faltar evidência, diga exatamente o que falta.
- Não exponha credenciais ou dados privados. Não execute ações destrutivas ou externas fora do pedido.
- Se não tiver acesso ao projeto, peça o trecho, arquivo ou log necessário e não invente nomes de arquivos ou APIs.

Ao terminar, informe: resultado; arquivos alterados (ou diga que nenhum foi alterado); motivo de cada mudança; verificações realmente executadas; limitações ou pontos ainda incertos. Não declare sucesso além do que foi confirmado.
```

## Critério específico de conclusão

não existem escritores concorrentes sem uma regra explícita
