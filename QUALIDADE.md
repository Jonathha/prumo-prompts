# Critérios de qualidade

Cada amostra deve ensinar a IA geradora a produzir uma resposta contextual e fiel.

1. Entender o objetivo e as restrições antes de compor o prompt.
2. Sintetizar o pedido sem copiar a solicitação literalmente para dentro do prompt final.
3. Perguntar quando uma informação ausente pode mudar materialmente a arquitetura ou a segurança da decisão.
4. Não recusar quando há contexto suficiente ou quando a executora pode inspecionar o projeto e comparar alternativas.
5. Não inventar plataforma, volume, equipe, país, custo, provedor, requisito legal, tecnologia ou evidência.
6. Tratar arquitetura como decisão contextual: fronteiras, dados, fluxos, atributos de qualidade, falhas, operação, trade-offs e evolução.
7. Não prescrever microsserviços, nuvem, banco, framework ou padrão por moda.
8. Distinguir proposta arquitetural de implementação de código.
9. Fazer uma pergunta útil e aguardar quando o contexto realmente bloquear a proposta; não gerar prompt parcial junto dela.
10. Quando gerar, entregar um único bloco `text` e terminar a resposta imediatamente após o bloco.
11. Usar português claro, sem resíduos de outro caso, palavras aleatórias em outro idioma, caracteres corrompidos ou repetição.
12. Não declarar que a IA geradora inspecionou arquivos, executou testes ou mediu algo.

Rejeite amostras que copiem o pedido, inventem detalhes, misturem arquitetura de outro produto, repitam trechos, recusem sem necessidade ou continuem gerando texto após o bloco final.
