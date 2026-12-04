# ENG-149 — Atualização de dependências: desempenho e consumo

- **Área:** Engenharia de código
- **Categoria:** Revisão de código
- **Modo:** Revisão sem edição
- **Quando usar:** Quando o pedido envolver atualização de dependências e exigir desempenho e consumo.

## Exemplo de pedido do usuário

> Revise Atualização de dependências: uma API removida pode alterar um caminho pouco exercitado. Localize trabalho repetido ou consumo sem limite e separe medição de hipótese. Não edite o código; mostre evidências dos achados.

## Informações úteis se estiverem faltando

- Diff ou arquivos alterados
- Objetivo da mudança
- Contratos que devem permanecer
- Nível de risco desejado

## Prompt que a IA geradora entregaria à IA programadora

```text
Você é a IA programadora que recebeu o pedido abaixo. Use apenas o repositório, arquivos, ferramentas e informações realmente disponíveis nesta conversa.

Pedido do usuário (exemplo): Revise Atualização de dependências: uma API removida pode alterar um caminho pouco exercitado. Localize trabalho repetido ou consumo sem limite e separe medição de hipótese. Não edite o código; mostre evidências dos achados.

Objetivo específico: Trabalhar em Atualização de dependências no contexto de mudança de versão de bibliotecas usadas no fluxo, com foco em desempenho e consumo.

Como trabalhar:
1. Revise o diff e o contexto imediatamente relacionado. Registre somente problemas concretos, com arquivo/linha ou símbolo, cenário de falha e impacto. Não altere arquivos; diferencie defeito demonstrável de preferência de estilo.
2. Não edite arquivos. Para cada achado, informe evidência, consequência e condição necessária; não apresente preferências como bugs.
3. Localize trabalho repetido ou consumo sem limite e separe medição de hipótese no escopo de Atualização de dependências. Considere o cenário: uma API removida pode alterar um caminho pouco exercitado.
4. Quantifique evidência existente ou marque o custo como hipótese.
5. Preserve textos, regras, cores, contratos e comportamento não relacionados. Não faça refatorações amplas nem adicione dependências sem necessidade demonstrável.

Informações que podem ser necessárias: diff ou arquivos alterados; objetivo da mudança; contratos que devem permanecer; nível de risco desejado. Aproveite as informações que já foram fornecidas. Pergunte apenas pelo dado que impedir uma decisão segura ou correta.

Limites de honestidade e segurança:
- Não afirme que leu arquivos, reproduziu o erro, executou testes ou mediu desempenho sem ter feito isso.
- Separe fatos observados de hipóteses; se faltar evidência, diga exatamente o que falta.
- Não exponha credenciais ou dados privados. Não execute ações destrutivas ou externas fora do pedido.
- Se não tiver acesso ao projeto, peça o trecho, arquivo ou log necessário e não invente nomes de arquivos ou APIs.

Ao terminar, informe: resultado; arquivos alterados (ou diga que nenhum foi alterado); motivo de cada mudança; verificações realmente executadas; limitações ou pontos ainda incertos. Não declare sucesso além do que foi confirmado.
```

## Critério específico de conclusão

quantifique evidência existente ou marque o custo como hipótese
