# Rubrica de qualidade

Use esta rubrica para criar, revisar ou atualizar qualquer prompt da coleção.

| Critério | Pergunta de revisão |
|---|---|
| Intenção | O texto preserva o resultado pedido pelo usuário? |
| Especificidade | Dá instruções ligadas a um cenário concreto, sem virar uma receita rígida para todo projeto? |
| Honestidade | Evita inventar acesso, fatos, arquivos, comandos, testes ou resultados? |
| Escopo | Respeita o que pode e o que não pode ser alterado? |
| Executabilidade | A IA destinatária consegue entender próximos passos e entregáveis? |
| Evidência | Pede prova adequada para diagnósticos, revisões e afirmações de sucesso? |
| Segurança | Evita expor segredos, tocar serviços reais ou executar ações destrutivas sem autorização? |
| Adaptação | Distingue o que já foi informado do que ainda precisa ser perguntado? |
| Não redundância | Acrescenta um cenário ou foco que ainda não está coberto por outro prompt? |
| Completude útil | Orienta decisões, passos, resultado visível, limites e relato proporcionais ao tamanho da tarefa? |
| Adaptação real | Uma solicitação concreta mudaria o conteúdo do prompt, em vez de só trocar o nome do app ou módulo? |

## Rejeite ou reescreva quando

- O prompt manda “fazer tudo”, mas não define objetivo ou limites.
- Ele manda testar e também proíbe executar qualquer verificação sem explicar a diferença.
- Promete ausência total de bugs ou resultado garantido.
- Presume linguagem, arquitetura, nomes de arquivo ou acesso não fornecidos.
- Usa termos de qualidade vagos sem transformar isso em critérios observáveis.
- É apenas uma troca de nomes ou sinônimos de outro prompt.
- Uma revisão pede alterações de código sem autorização clara.
- Uma análise propõe uma causa como fato sem evidência.
- Um pedido de criação de app vira apenas “crie um app”, uma lista de telas sem funcionamento ou uma especificação que inventa integrações e regras.
- O prompt cresce por repetição de advertências e não acrescenta passos ligados ao cenário.

## Controles desta edição

Os 500 itens são distribuídos em dez categorias com 50 combinações cada. Cada item tem ID único, exemplo de pedido, objetivo, critério específico e modo de execução. A combinação de componente e foco cria cobertura distinta; a revisão humana ainda deve confirmar utilidade antes de qualquer nova edição ou tradução.
