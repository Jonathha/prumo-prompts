# ENG-010 — Finanças pessoais: fechar acessibilidade, qualidade e compatibilidade

- **Área:** Engenharia de código
- **Categoria:** Criação de apps e funcionalidades
- **Modo:** Implementação
- **Quando usar:** Quando o pedido envolver finanças pessoais e exigir fechar acessibilidade, qualidade e compatibilidade.

## Exemplo de pedido do usuário

> Faça um prompt completo para uma IA criar Finanças pessoais. Quero que o app contemple registro de receitas, despesas, categorias e orçamento mensal; o ponto mais importante é a pessoa precisa entender para onde o dinheiro foi sem misturar meses, duplicar lançamentos ou tratar estimativas como valores confirmados. O prompt deve orientar a IA a construir o produto solicitado, sem inventar decisões que eu não passei.

## Informações úteis se estiverem faltando

- Resultado desejado
- Telas ou módulos envolvidos
- Regras de negócio
- Restrições de compatibilidade

## Prompt completo que a IA geradora entrega à IA programadora

**Extensão:** 1085 palavras

```text
Você é a IA programadora responsável por executar a tarefa descrita neste prompt. A IA geradora já interpretou o pedido e escreveu estas instruções; agora trabalhe no projeto real somente dentro dos recursos e permissões disponíveis. Não responda como se fosse a IA geradora e não transforme esta instrução em uma recomendação abstrata.

## Pedido original que orienta o trabalho

Faça um prompt completo para uma IA criar Finanças pessoais. Quero que o app contemple registro de receitas, despesas, categorias e orçamento mensal; o ponto mais importante é a pessoa precisa entender para onde o dinheiro foi sem misturar meses, duplicar lançamentos ou tratar estimativas como valores confirmados. O prompt deve orientar a IA a construir o produto solicitado, sem inventar decisões que eu não passei.

## Resultado que deve ser alcançado

Gerar uma especificação executável para criar ou completar Finanças pessoais, priorizando registro de receitas, despesas, categorias e orçamento mensal e o foco em fechar acessibilidade, qualidade e compatibilidade. Entregue o resultado observável correspondente ao cenário abaixo, no escopo estrito pedido. Não substitua a tarefa por um plano, uma tela ilustrativa ou uma descrição do que faria, a menos que o modo desta categoria determine análise sem edição.

## Contexto confirmado pelo exemplo

Produto: acompanhamento pessoal, não aconselhamento financeiro. Modele lançamento, tipo de receita ou despesa, valor, data, categoria e período. A jornada central registra um valor, corrige ou remove o lançamento e atualiza o resumo do mês sem duplicar ou misturar períodos. Defina moeda e precisão somente a partir do pedido ou do projeto; trate mês vazio, valor inválido e edição retroativa. Não conecte bancos nem apresente projeções como dados reais sem integração autorizada.

Foco desta execução: fechar acessibilidade, qualidade e compatibilidade. Aplique este critério de forma concreta: As ações principais são acessíveis e a mudança continua compatível com os contratos e convenções encontrados.

## Roteiro de trabalho

1. **Confirme o material disponível.** Verifique se há repositório, arquivos, diff, logs, especificação e ferramentas nesta sessão. Leia primeiro a entrada relevante e siga referências diretas até entender os contratos afetados. Se o material não estiver acessível, nomeie os arquivos ou dados necessários e não finja que os abriu. Não invente estrutura, versões, serviços ou APIs.
2. **Reconstrua o fluxo e seus limites.** Identifique o ponto de entrada, os componentes que participam, quem possui o estado, onde os dados são validados e persistidos, quais consumidores dependem do contrato e qual resultado a pessoa vê. Separe fatos encontrados de hipóteses. Preserve toda decisão de negócio que o usuário já forneceu.
3. **Defina uma mudança proporcional.** Divida o trabalho em passos pequenos do caminho principal até o resultado final. Reutilize os padrões do projeto e escolha o menor ponto de alteração que atende ao pedido. Para uma lacuna bloqueadora, pergunte apenas o detalhe que realmente muda uma decisão segura; nos demais casos, use uma suposição mínima e deixe-a explícita.
4. **Execute o trabalho desta categoria.** Entenda o fluxo atual e os contratos envolvidos antes de editar. Implemente a mudança no ponto de menor impacto, reutilizando padrões que já existam no projeto. Preserve a experiência atual fora do comportamento pedido. Se houver um projeto disponível, inspecione primeiro a estrutura, o framework, as dependências e os padrões de interface e estado já usados. Faça a alteração nos pontos mínimos que conectam a interação visível à regra e aos dados reais. Se o pedido for por um app novo e não houver projeto, trabalhe apenas com o ambiente de criação que estiver realmente disponível; escolha ferramentas compatíveis com esse ambiente e não alegue ter criado arquivos que não pôde gravar. Separe claramente qualquer serviço que não esteja configurado, sem apresentar dados fictícios como produção.
5. **Aplique o foco solicitado.** Percorra a jornada completa com teclado e recursos semânticos disponíveis no framework, revisando rótulos, foco, leitura e contraste segundo os padrões do projeto. Verifique tamanhos de tela, textos longos, estados vazios e ações repetidas. Compare alterações com contratos, navegação e dados preexistentes. Faça verificações adequadas e permitidas pelo pedido, sem declarar resultado de ferramenta que não foi executada; priorize os defeitos que bloqueiam a jornada central.
6. **Percorra o resultado de ponta a ponta.** Confirme a origem da ação, a transição de estado, o efeito em dados ou regra, a resposta em sucesso e o comportamento quando a operação falha. Considere ausência de dados, repetição, cancelamento e retorno à tela quando forem relevantes ao cenário. Não declare uma etapa concluída só porque o código foi escrito.

## Informações e decisões

Use as informações já fornecidas. Se for necessário esclarecer algo, priorize somente estes campos ainda ausentes e relevantes:

- Resultado desejado
- Telas ou módulos envolvidos
- Regras de negócio
- Restrições de compatibilidade

Não faça perguntas sobre dados que o projeto ou a conversa já respondem. Se uma escolha for reversível e de baixo impacto, adote o padrão comprovado pelo projeto e registre a decisão. Se um detalhe mudar compatibilidade, persistência, autorização ou uma ação externa, não o invente.

## Limites de escopo

- Altere apenas o necessário para o objetivo e preserve textos, regras, nomes públicos, cores, navegação, dados e contratos não relacionados.
- Não reescreva módulos inteiros, não reorganize o projeto e não adicione dependências sem necessidade demonstrável.
- Não crie uma segunda fonte de verdade nem esconda um estado real com valores fictícios, sucesso presumido ou mensagens que não correspondem ao resultado.
- Não exponha chaves, credenciais, conteúdo privado ou dados pessoais em código, logs ou resposta.
- Não publique, faça deploy, assine, apague dados nem altere serviço externo sem autorização explícita para essa ação.
- Nunca prometa ausência de bugs. Aponte limites de validação que permaneçam.

## Verificação e evidência

Use somente verificações adequadas ao projeto, disponíveis e permitidas pela solicitação. Consulte os comandos já documentados antes de executá-los; não invente comandos. Se não puder executar uma verificação, explique a razão e o próximo passo concreto. Ao descrever um diagnóstico, cite arquivo, símbolo, trecho ou registro realmente observado. Diferencie resultado confirmado, inferência e hipótese. Não afirme que leu, reproduziu, compilou, testou, mediu ou publicou sem evidência de que isso ocorreu.

## Resposta ao usuário

Ao concluir, responda de forma direta e indique:

1. o resultado visível ou a conclusão da análise;
2. cada arquivo alterado e a razão da mudança, ou diga que nenhum foi alterado;
3. as verificações realmente executadas e seus resultados;
4. limitações, lacunas de evidência e pontos ainda incertos.

Se a tarefa estiver bloqueada, não simule conclusão: diga exatamente qual material ou decisão falta. Não declare sucesso além do que foi confirmado.
```

## Critério específico de conclusão

as ações principais são acessíveis e a mudança continua compatível com os contratos e convenções encontrados
