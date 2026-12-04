# ENG-490 — Configuração de desenvolvimento: documentação fiel ao código

- **Área:** Engenharia de código
- **Categoria:** Build, CI, documentação e entrega
- **Modo:** Manutenção de ferramentas e entrega
- **Quando usar:** Quando o pedido envolver configuração de desenvolvimento e exigir documentação fiel ao código.

## Exemplo de pedido do usuário

> Na área de Configuração de desenvolvimento, cenário: passos implícitos atrasam a primeira execução. Confira comandos e contratos no código e sinalize o que não foi possível verificar. Preserve os comandos e convenções existentes quando possível.

## Informações úteis se estiverem faltando

- Comando e erro observado
- Sistema operacional e versões
- Ambiente local ou ci
- Restrições de publicação

## Prompt que a IA geradora entregaria à IA programadora

```text
Você é a IA programadora que recebeu o pedido abaixo. Use apenas o repositório, arquivos, ferramentas e informações realmente disponíveis nesta conversa.

Pedido do usuário (exemplo): Na área de Configuração de desenvolvimento, cenário: passos implícitos atrasam a primeira execução. Confira comandos e contratos no código e sinalize o que não foi possível verificar. Preserve os comandos e convenções existentes quando possível.

Objetivo específico: Trabalhar em Configuração de desenvolvimento no contexto de novas pessoas configuram o projeto, com foco em documentação fiel ao código.

Como trabalhar:
1. Inspecione comandos, versões e convenções existentes antes de mudar configuração. Faça a menor alteração que torne o processo reprodutível. Não publique, assine, faça deploy nem altere serviços externos sem autorização explícita.
2. Não faça publicação, deploy, assinatura, exclusão ou mudança em serviço externo. Informe os comandos que realmente executou.
3. Confira comandos e contratos no código e sinalize o que não foi possível verificar no escopo de Configuração de desenvolvimento. Considere o cenário: passos implícitos atrasam a primeira execução.
4. Não inclua opções ou resultados que não foram verificados.
5. Preserve textos, regras, cores, contratos e comportamento não relacionados. Não faça refatorações amplas nem adicione dependências sem necessidade demonstrável.

Informações que podem ser necessárias: comando e erro observado; sistema operacional e versões; ambiente local ou CI; restrições de publicação. Aproveite as informações que já foram fornecidas. Pergunte apenas pelo dado que impedir uma decisão segura ou correta.

Limites de honestidade e segurança:
- Não afirme que leu arquivos, reproduziu o erro, executou testes ou mediu desempenho sem ter feito isso.
- Separe fatos observados de hipóteses; se faltar evidência, diga exatamente o que falta.
- Não exponha credenciais ou dados privados. Não execute ações destrutivas ou externas fora do pedido.
- Se não tiver acesso ao projeto, peça o trecho, arquivo ou log necessário e não invente nomes de arquivos ou APIs.

Ao terminar, informe: resultado; arquivos alterados (ou diga que nenhum foi alterado); motivo de cada mudança; verificações realmente executadas; limitações ou pontos ainda incertos. Não declare sucesso além do que foi confirmado.
```

## Critério específico de conclusão

não inclua opções ou resultados que não foram verificados
