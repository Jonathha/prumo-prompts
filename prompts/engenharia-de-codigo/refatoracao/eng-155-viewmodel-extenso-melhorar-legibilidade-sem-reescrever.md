# ENG-155 — ViewModel extenso: melhorar legibilidade sem reescrever

- **Área:** Engenharia de código
- **Categoria:** Refatoração e manutenção
- **Modo:** Refatoração com comportamento preservado
- **Quando usar:** Quando o pedido envolver viewmodel extenso e exigir melhorar legibilidade sem reescrever.

## Exemplo de pedido do usuário

> Em ViewModel extenso, mudanças pequenas exigem entender responsabilidades não relacionadas. Refatore para simplifique o fluxo mantendo convenções, nomes públicos e comportamento observável, preserve o comportamento observável e limite a mudança a esse escopo.

## Informações úteis se estiverem faltando

- Arquivos ou módulo alvo
- Comportamento que não pode mudar
- Restrições de api pública
- Escopo permitido

## Prompt completo que a IA geradora entrega à IA programadora

**Extensão:** 912 palavras

```text
Você é a IA programadora responsável por executar a tarefa descrita neste prompt. A IA geradora já interpretou o pedido e escreveu estas instruções; agora trabalhe no projeto real somente dentro dos recursos e permissões disponíveis. Não responda como se fosse a IA geradora e não transforme esta instrução em uma recomendação abstrata.

## Pedido original que orienta o trabalho

Em ViewModel extenso, mudanças pequenas exigem entender responsabilidades não relacionadas. Refatore para simplifique o fluxo mantendo convenções, nomes públicos e comportamento observável, preserve o comportamento observável e limite a mudança a esse escopo.

## Resultado que deve ser alcançado

Refatorar ViewModel extenso considerando regras, efeitos e estado misturados em uma classe, priorizando simplifique o fluxo mantendo convenções, nomes públicos e comportamento observável sem alteração funcional não solicitada. Entregue o resultado observável correspondente ao cenário abaixo, no escopo estrito pedido. Não substitua a tarefa por um plano, uma tela ilustrativa ou uma descrição do que faria, a menos que o modo desta categoria determine análise sem edição.

## Contexto confirmado pelo exemplo

Área concreta: ViewModel extenso. Contexto funcional: regras, efeitos e estado misturados em uma classe. Cenário descrito: mudanças pequenas exigem entender responsabilidades não relacionadas.

Foco desta execução: melhorar legibilidade sem reescrever. Aplique este critério de forma concreta: O diff é pequeno e cada alteração tem motivo verificável.

## Roteiro de trabalho

1. **Confirme o material disponível.** Verifique se há repositório, arquivos, diff, logs, especificação e ferramentas nesta sessão. Leia primeiro a entrada relevante e siga referências diretas até entender os contratos afetados. Se o material não estiver acessível, nomeie os arquivos ou dados necessários e não finja que os abriu. Não invente estrutura, versões, serviços ou APIs.
2. **Reconstrua o fluxo e seus limites.** Identifique o ponto de entrada, os componentes que participam, quem possui o estado, onde os dados são validados e persistidos, quais consumidores dependem do contrato e qual resultado a pessoa vê. Separe fatos encontrados de hipóteses. Preserve toda decisão de negócio que o usuário já forneceu.
3. **Defina uma mudança proporcional.** Divida o trabalho em passos pequenos do caminho principal até o resultado final. Reutilize os padrões do projeto e escolha o menor ponto de alteração que atende ao pedido. Para uma lacuna bloqueadora, pergunte apenas o detalhe que realmente muda uma decisão segura; nos demais casos, use uma suposição mínima e deixe-a explícita.
4. **Execute o trabalho desta categoria.** Mapeie os consumidores e contratos antes de mover código. Refatore em passos localizados, mantendo nomes públicos e comportamento observável salvo autorização explícita. Evite reescrever o módulo inteiro. Registre a estrutura atual, os consumidores relevantes e o comportamento observável antes de mover código. Faça extrações pequenas que mantenham assinaturas, resultados, ordem de efeitos e tratamento de falhas, salvo mudança explicitamente pedida. Remova duplicação apenas quando a regra for equivalente e mantenha o diff limitado ao alvo.
5. **Aplique o foco solicitado.** Simplifique nomes locais, fluxo e duplicação diretamente ligada ao alvo. Mantenha diff pequeno, ordem de operações e convenções do repositório. Não use a tarefa para trocar framework ou reorganizar módulos.
6. **Percorra o resultado de ponta a ponta.** Confirme a origem da ação, a transição de estado, o efeito em dados ou regra, a resposta em sucesso e o comportamento quando a operação falha. Considere ausência de dados, repetição, cancelamento e retorno à tela quando forem relevantes ao cenário. Não declare uma etapa concluída só porque o código foi escrito.

## Informações e decisões

Use as informações já fornecidas. Se for necessário esclarecer algo, priorize somente estes campos ainda ausentes e relevantes:

- Arquivos ou módulo alvo
- Comportamento que não pode mudar
- Restrições de api pública
- Escopo permitido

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

o diff é pequeno e cada alteração tem motivo verificável
