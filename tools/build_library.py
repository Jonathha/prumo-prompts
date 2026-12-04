#!/usr/bin/env python3
"""Build the first 500-item domain for Prumo Prompts."""
from pathlib import Path
import json
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
FENCE = chr(96) * 3

CATEGORIES = [
    {
        "slug": "implementacao",
        "name": "Implementação de funcionalidades",
        "mode": "Implementação",
        "workflow": "Entenda o fluxo atual e os contratos envolvidos antes de editar. Implemente a mudança no ponto de menor impacto, reutilizando padrões que já existam no projeto. Preserve a experiência atual fora do comportamento pedido.",
        "fields": ["resultado desejado", "telas ou módulos envolvidos", "regras de negócio", "restrições de compatibilidade"],
        "request": "No fluxo de {context}, estou vendo este problema: {scenario}. Quero que você {ask}. Preserve os demais comportamentos.",
        "objective": "Implementar {ask} em {name}, levando em conta {context}.",
        "deliverable": "A alteração funcional solicitada, os arquivos tocados e as verificações realmente executadas.",
        "components": [
            ("Autenticação e sessão", "renovação de sessão depois de uma expiração", "a pessoa é enviada ao login e, depois de entrar, perde a tela protegida que tentou abrir"),
            ("Preferências do perfil", "salvamento de preferências entre sessões", "a preferência de idioma volta ao padrão ao reabrir o app"),
            ("Listas paginadas", "carregamento de mais resultados ao chegar ao fim da lista", "novos resultados devem ser anexados sem apagar os que já aparecem"),
            ("Busca e filtros", "combinação de texto de busca com filtros ativos", "o resultado precisa refletir busca e filtros ao mesmo tempo"),
            ("Envio de arquivos", "retomada de um envio interrompido", "o usuário precisa saber se o envio pode continuar ou deve começar de novo"),
            ("Notificações", "preferência individual para tipos de notificação", "desativar um tipo não pode desativar os demais"),
            ("Modo offline", "consulta dos dados locais quando a rede cai", "a tela deve distinguir conteúdo local de falha de atualização"),
            ("Formulários dinâmicos", "validação de campos que dependem de outra resposta", "campos condicionais precisam respeitar a opção selecionada"),
            ("Sincronização de configurações", "resolução de alterações locais e remotas", "uma edição recente não deve ser substituída silenciosamente"),
            ("Navegação por teclado", "uso do fluxo sem depender de toque", "o foco precisa seguir uma ordem previsível e permitir concluir a ação"),
        ],
        "focuses": [
            ("criar o fluxo mínimo completo", "adicione o comportamento principal", "o fluxo funciona do início ao resultado final e mantém os contratos existentes"),
            ("validar entradas e regras de negócio", "adicione validação das entradas e das regras", "entradas válidas são aceitas e inválidas recebem tratamento claro"),
            ("cobrir estados de carregamento, sucesso e falha", "trate carregamento, sucesso, vazio e falha", "cada estado tem transição definida e não deixa a tela presa"),
            ("integrar com o estado e a navegação atuais", "integre o fluxo ao estado e à navegação existentes", "não cria uma segunda fonte de verdade nem caminhos de navegação conflitantes"),
            ("preservar acessibilidade e compatibilidade", "mantenha navegação acessível e compatibilidade com o comportamento atual", "controles continuam operáveis por teclado/leitor de tela quando aplicável"),
        ],
    },
    {
        "slug": "depuracao",
        "name": "Depuração e correção de bugs",
        "mode": "Investigação e correção",
        "workflow": "Reproduza o caminho do erro usando o código, logs e passos disponíveis. Siga dados e estados desde a origem até o ponto de falha. Corrija a causa comprovada; não esconda sintomas com atrasos, capturas genéricas ou valores fixos.",
        "fields": ["passos para reproduzir", "resultado atual e esperado", "mensagem ou stack trace", "versão e ambiente afetados"],
        "request": "No fluxo de {context}, acontece isto: {scenario}. {ask_cap}. Corrija apenas a causa desse problema.",
        "objective": "Investigar {name} no cenário de {context} e {ask} com uma correção localizada.",
        "deliverable": "Causa confirmada com evidência, correção mínima, proteção contra regressão e verificações realizadas.",
        "components": [
            ("Inicialização do aplicativo", "crash que ocorre somente na primeira abertura", "o app fecha antes de mostrar a tela inicial"),
            ("Sessão expirada", "redirecionamento repetido depois da expiração", "o usuário fica preso entre login e tela protegida"),
            ("Paginação", "itens repetidos ao carregar a página seguinte", "a duplicação aparece apenas depois de rolar até o fim"),
            ("Envio de arquivo", "progresso que para sem erro visível", "o indicador não avança mesmo com a conexão ativa"),
            ("Estado da tela", "conteúdo antigo depois de trocar de conta", "a tela mostra dados da conta anterior até ser reaberta"),
            ("Datas e horários", "horário exibido diferente do valor salvo", "o erro aparece em dispositivos com outro fuso horário"),
            ("Cache", "resultado desatualizado depois de salvar uma edição", "reabrir a tela ainda mostra o valor antigo"),
            ("Tarefas assíncronas", "resultado tardio que sobrescreve uma solicitação recente", "uma resposta antiga chega depois da resposta nova"),
            ("Validação de formulário", "entrada inválida que passa pela validação", "o problema ocorre no limite permitido do campo"),
            ("Migração de dados", "falha ao abrir dados criados por uma versão anterior", "a atualização encerra a tela durante a leitura dos dados"),
        ],
        "focuses": [
            ("isolar uma reprodução mínima", "reduza o caso a passos reproduzíveis", "a hipótese explica o comportamento com os passos fornecidos"),
            ("seguir o fluxo de dados", "rastreie a origem, as transformações e o destino dos dados", "a causa aponta o primeiro ponto em que o valor diverge"),
            ("verificar concorrência e cancelamento", "inspecione ordem, cancelamento e propriedade das tarefas assíncronas", "uma resposta obsoleta não consegue substituir estado mais recente"),
            ("examinar limites e estados extremos", "teste mentalmente limites, ausência de dados e transições incompletas", "o caso de borda não causa crash, perda ou estado inválido"),
            ("proteger contra regressão", "adicione ou indique a menor proteção contra recorrência", "a correção cobre o cenário sem mascarar falhas não relacionadas"),
        ],
    },
    {
        "slug": "revisao",
        "name": "Revisão de código",
        "mode": "Revisão sem edição",
        "workflow": "Revise o diff e o contexto imediatamente relacionado. Registre somente problemas concretos, com arquivo/linha ou símbolo, cenário de falha e impacto. Não altere arquivos; diferencie defeito demonstrável de preferência de estilo.",
        "fields": ["diff ou arquivos alterados", "objetivo da mudança", "contratos que devem permanecer", "nível de risco desejado"],
        "request": "Revise {name}: {scenario}. {ask_cap}. Não edite o código; mostre evidências dos achados.",
        "objective": "Revisar {name} considerando {context}, priorizando {ask}.",
        "deliverable": "Achados ordenados por severidade, evidência localizada, impacto, condição de reprodução e recomendação; se não houver achados, declare o escopo revisado.",
        "components": [
            ("Autorização", "usuários com papéis diferentes acessando a mesma operação", "um usuário pode tentar agir sobre recurso de outra conta"),
            ("Estado da sessão", "renovação e encerramento de credenciais", "uma tela pode continuar aberta depois de sair da conta"),
            ("Upload", "arquivos grandes ou enviados em conexão instável", "falhas parciais podem deixar metadados e arquivo divergentes"),
            ("Dados paginados", "ordenação e carregamento incremental", "mudanças entre páginas podem repetir ou omitir registros"),
            ("Concorrência assíncrona", "cancelamento e respostas fora de ordem", "uma tarefa pode atualizar um componente que já foi fechado"),
            ("Persistência local", "leitura e gravação de dados do usuário", "uma falha de gravação pode parecer sucesso para a interface"),
            ("Tratamento de erros", "falhas de rede e erros inesperados", "mensagens genéricas podem esconder uma falha recuperável"),
            ("Consistência do cache", "atualização e invalidação de dados", "uma tela pode combinar versões diferentes do mesmo dado"),
            ("Ciclo de vida da navegação", "retorno à tela depois de sair e voltar", "listeners ou tarefas podem continuar ativos indevidamente"),
            ("Atualização de dependências", "mudança de versão de bibliotecas usadas no fluxo", "uma API removida pode alterar um caminho pouco exercitado"),
        ],
        "focuses": [
            ("correção funcional", "caminhos normais e estados de erro", "relate apenas um cenário concreto que contradiz o requisito"),
            ("segurança e limites de confiança", "identidade, autorização e dados não confiáveis", "explique a fronteira violada e o impacto sem inventar exploração"),
            ("casos de borda", "valores vazios, duplicados, limites e transições", "aponte a condição precisa que provoca a falha"),
            ("desempenho e consumo", "trabalho repetido, alocação e operações de I/O", "quantifique evidência existente ou marque o custo como hipótese"),
            ("contratos e testes", "compatibilidade de APIs, estados e cobertura", "aponte quebra reproduzível ou cobertura ausente ligada ao risco"),
        ],
    },
    {
        "slug": "refatoracao",
        "name": "Refatoração e manutenção",
        "mode": "Refatoração com comportamento preservado",
        "workflow": "Mapeie os consumidores e contratos antes de mover código. Refatore em passos localizados, mantendo nomes públicos e comportamento observável salvo autorização explícita. Evite reescrever o módulo inteiro.",
        "fields": ["arquivos ou módulo alvo", "comportamento que não pode mudar", "restrições de API pública", "escopo permitido"],
        "request": "Em {name}, {scenario}. Refatore para {ask}, preserve o comportamento observável e limite a mudança a esse escopo.",
        "objective": "Refatorar {name} considerando {context}, priorizando {ask} sem alteração funcional não solicitada.",
        "deliverable": "Refatoração localizada, contratos preservados e descrição das equivalências verificadas.",
        "components": [
            ("ViewModel extenso", "regras, efeitos e estado misturados em uma classe", "mudanças pequenas exigem entender responsabilidades não relacionadas"),
            ("Validação duplicada", "regras repetidas em telas e serviços", "uma regra corrigida num lugar permanece antiga em outro"),
            ("Cliente de rede", "configuração, chamadas e parsing concentrados", "alterar um endpoint afeta configuração compartilhada"),
            ("Acesso a persistência", "telas consultando diretamente detalhes do armazenamento", "trocar a implementação exige editar muitos consumidores"),
            ("Mapeamento de estado", "conversões repetidas entre domínio e interface", "os mesmos estados recebem nomes ou valores diferentes"),
            ("Tratamento de falhas", "exceções convertidas de maneiras diferentes", "uma falha pode sumir ou ser exibida duas vezes"),
            ("Leitura de configuração", "valores e padrões espalhados pelo código", "ambientes diferentes acabam usando valores inconsistentes"),
            ("Cadeia de callbacks", "operações aninhadas e difíceis de cancelar", "a ordem de conclusão depende de detalhes implícitos"),
            ("Modelos compartilhados", "tipos usados por rede, domínio e interface", "uma alteração de transporte quebra telas sem necessidade"),
            ("Helpers legados", "funções utilitárias com dependências indiretas", "remover uma função pode quebrar chamadas não óbvias"),
        ],
        "focuses": [
            ("separar responsabilidades", "extraia uma responsabilidade coesa com dependências explícitas", "cada parte tem uma função clara sem criar camadas vazias"),
            ("eliminar duplicação real", "centralize apenas lógica realmente equivalente", "os consumidores usam a mesma regra e diferenças legítimas continuam explícitas"),
            ("clarificar contratos e tipos", "torne entradas, saídas e estados inválidos mais explícitos", "os contratos antigos continuam compatíveis"),
            ("reduzir acoplamento", "inverta dependências concretas somente onde há benefício comprovado", "o módulo pode ser alterado sem cascata de mudanças não relacionadas"),
            ("melhorar legibilidade sem reescrever", "simplifique o fluxo mantendo a estrutura e os padrões do projeto", "o diff é pequeno e cada alteração tem motivo verificável"),
        ],
    },
    {
        "slug": "testes",
        "name": "Testes e garantia de qualidade",
        "mode": "Testes no escopo solicitado",
        "workflow": "Identifique o framework e convenções existentes. Cubra comportamento observável com testes determinísticos, sem depender de rede, relógio ou estado global real quando houver alternativa local. Não altere lógica de produção para facilitar um teste sem justificar.",
        "fields": ["comportamento que precisa ser coberto", "framework de testes existente", "dependências que devem ser simuladas", "comandos que podem ser executados"],
        "request": "Crie testes para {name}. Cenário: {scenario}. {ask_cap}. Use as convenções existentes e não altere lógica de produção sem necessidade.",
        "objective": "Adicionar cobertura de testes para {name} considerando {context}, com foco em {ask}.",
        "deliverable": "Testes determinísticos com nomes legíveis, cenário coberto e resultado dos comandos realmente executados.",
        "components": [
            ("Validação de domínio", "regras de limites e combinações de campos", "valores na fronteira podem ser aceitos ou rejeitados incorretamente"),
            ("Expiração de sessão", "renovação, falha e logout", "o resultado precisa ser previsível sem esperar o relógio real"),
            ("Parsing de API", "respostas completas, parciais e inválidas", "campos ausentes ou formatos antigos podem quebrar a tela"),
            ("Comportamento do repositório", "resultados locais e remotos", "a fonte escolhida depende do estado de conexão"),
            ("Invalidação de cache", "edição, remoção e atualização", "dados obsoletos podem continuar sendo retornados"),
            ("Transições da interface", "carregamento, vazio, sucesso e erro", "cliques repetidos podem iniciar operações duplicadas"),
            ("Cancelamento assíncrono", "saída de tela antes da conclusão", "resposta tardia pode publicar estado depois do cancelamento"),
            ("Migração de banco", "dados existentes antes e depois da atualização", "uma instalação antiga pode perder valores"),
            ("Acessibilidade", "semântica e navegação de controles", "rótulos ou ordem de foco podem ficar ausentes"),
            ("Regressão relatada", "passos que antes produziam um defeito", "a correção precisa falhar no teste antes e passar depois"),
        ],
        "focuses": [
            ("caminho principal e falhas", "inclua sucesso e a falha recuperável mais importante", "asserções verificam resultado visível e não detalhes frágeis de implementação"),
            ("fronteiras e entradas inválidas", "cubra limites, ausência e formatos incorretos", "cada caso explica a regra esperada"),
            ("integração entre estado e dependências", "verifique a interação entre componentes usando fakes locais", "o teste não acessa serviços externos nem dados reais"),
            ("reprodução de regressão", "converta os passos fornecidos em um caso reproduzível", "o teste demonstra o defeito sem a correção e protege o comportamento corrigido"),
            ("determinismo e isolamento", "controle relógio, concorrência e estado compartilhado quando necessário", "o resultado não depende da ordem ou de uma conexão real"),
        ],
    },
    {
        "slug": "desempenho",
        "name": "Desempenho e uso de recursos",
        "mode": "Investigação de desempenho",
        "workflow": "Localize o caminho crítico e procure evidência antes de otimizar. Use métricas, profiler, logs ou medições já disponíveis. Se não houver baseline, indique como medi-lo e separe hipótese de fato. Preserve correção e legibilidade.",
        "fields": ["operação lenta ou recurso consumido", "volume e dispositivo", "métrica observada", "baseline e condições de medição"],
        "request": "Em {name}, observamos: {scenario}. Investigue e {ask}. Meça ou indique como medir antes de alterar o código.",
        "objective": "Investigar custo de {name} considerando {context}, buscando {ask} sem regressão funcional.",
        "deliverable": "Gargalo sustentado por evidência, alteração proporcional se autorizada, comparação antes/depois ou plano de medição quando não houver dados.",
        "components": [
            ("Rolagem de lista grande", "centenas de itens com atualização frequente", "a rolagem apresenta quadros perdidos"),
            ("Miniaturas de mídia", "decodificação e exibição de imagens", "a primeira abertura consome memória e demora"),
            ("Busca local", "filtro de coleção enquanto o usuário digita", "a interface trava em coleções maiores"),
            ("Consultas ao banco", "telas que combinam várias tabelas", "o tempo cresce muito com o volume de registros"),
            ("Inicialização", "leitura e configuração antes da primeira tela", "a tela inicial aparece tarde em dispositivos modestos"),
            ("Envio de arquivos", "transferência de arquivos grandes", "memória cresce durante a operação"),
            ("Crescimento do cache", "armazenamento local ao longo do uso", "o cache ocupa espaço sem limite claro"),
            ("Atualizações da interface", "renderização após mudanças pequenas de estado", "componentes não relacionados redesenham juntos"),
            ("Sincronização em segundo plano", "tarefas periódicas com rede instável", "o consumo de bateria aumenta sem progresso útil"),
            ("Registro de eventos", "logging detalhado em caminhos frequentes", "escritas de log aumentam I/O e volume de dados"),
        ],
        "focuses": [
            ("identificar o gargalo dominante", "compare etapas e elimine primeiro a hipótese mais custosa", "a causa está ligada a uma medição ou evidência observável"),
            ("reduzir trabalho repetido", "procure recomputação, decodificação ou consulta repetida", "o trabalho redundante cai sem dados desatualizados"),
            ("limitar consumo de memória", "observe ciclo de vida, retenção e tamanho de buffers", "recursos são liberados ou limitados em sucesso, falha e cancelamento"),
            ("melhorar latência sem piorar a rede", "diferencie espera de rede de processamento local", "a mudança não aumenta tentativas ou tráfego sem necessidade"),
            ("validar o ganho sem regressões", "compare as mesmas condições antes e depois", "o ganho é relatado com limites da medição e comportamento preservado"),
        ],
    },
    {
        "slug": "arquitetura",
        "name": "Arquitetura e desenho técnico",
        "mode": "Proposta sem implementação",
        "workflow": "Entenda requisitos, módulos e restrições existentes. Apresente uma proposta proporcional, pelo menos uma alternativa e os custos de cada opção. Não edite código nesta tarefa; destaque decisões que dependem de informação ausente.",
        "fields": ["objetivos e não objetivos", "módulos e sistemas envolvidos", "limites de escala ou disponibilidade", "restrições de migração e prazo"],
        "request": "Quero desenhar a arquitetura de {name}. Contexto: {scenario}. Faça uma proposta com foco em {focus_name}; ainda não implemente nada.",
        "objective": "Desenhar uma solução para {name} considerando {context}, com foco em {ask} e sem assumir requisitos ausentes.",
        "deliverable": "Proposta, alternativas, fluxo de dados/responsabilidades, riscos, migração incremental e decisões ainda abertas.",
        "components": [
            ("Limites entre módulos", "funcionalidades que compartilham modelos e regras", "mudanças numa área exigem alterações inesperadas em outras"),
            ("Fronteira de autenticação", "identidade, sessão e autorização", "mais de um componente decide sozinho quem pode agir"),
            ("Armazenamento local e remoto", "dados que precisam existir offline e na nuvem", "conflitos podem sobrescrever versões"),
            ("Sincronização offline", "edições locais enviadas depois da reconexão", "ordem e resolução de conflitos ainda não estão definidas"),
            ("Cliente de API", "serviços com contratos e autenticação comuns", "cada tela configura rede e trata erro de um jeito"),
            ("Fluxo de notificações", "eventos do servidor e preferências locais", "notificações duplicadas ou fora de contexto são possíveis"),
            ("Propriedade de estado", "estado compartilhado entre telas e processos", "mais de uma camada pode gravar a mesma informação"),
            ("Alternância de contas", "dados locais de múltiplos usuários", "cache e credenciais podem se misturar"),
            ("Evolução de esquema", "instalações com versões diferentes de dados", "a atualização precisa preservar instalações antigas"),
            ("Limites de telemetria", "eventos úteis para operação sem coletar conteúdo privado", "a equipe não sabe quais dados podem ser enviados"),
        ],
        "focuses": [
            ("responsabilidade e propriedade", "defina qual módulo possui cada regra e cada dado", "não existem escritores concorrentes sem uma regra explícita"),
            ("ciclo de vida dos dados", "descreva criação, atualização, expiração e exclusão", "estados e retenção estão definidos para sucesso e falha"),
            ("falhas e recuperação", "mapeie falhas parciais e caminhos de recuperação", "a proposta evita perda silenciosa e estados impossíveis"),
            ("consistência e crescimento", "explique garantias de consistência e limites conhecidos", "tradeoffs de escala são explícitos sem promessas sem evidência"),
            ("migração incremental", "planeje compatibilidade e passos reversíveis", "há caminho de adoção sem reescrita total nem quebra de clientes"),
        ],
    },
    {
        "slug": "seguranca",
        "name": "Segurança e privacidade",
        "mode": "Revisão defensiva",
        "workflow": "Faça análise passiva do código e das configurações fornecidas. Identifique ativos, fronteiras de confiança e impacto plausível. Não tente explorar sistemas, contas ou serviços reais; não revele segredos. Recomende mitigação proporcional e verificável.",
        "fields": ["componente e fronteiras de confiança", "tipo de dado protegido", "papéis e permissões", "restrições de análise"],
        "request": "Revise {name}. Contexto: {scenario}. Dê atenção a {focus_name} e faça uma análise defensiva; não tente explorar sistemas reais.",
        "objective": "Avaliar riscos em {name} considerando {context}, com atenção a {ask} e recomendações defensivas.",
        "deliverable": "Achados com severidade justificada, pré-condições, impacto, evidência no código e mitigação mínima; limitações da revisão explicitadas.",
        "components": [
            ("Autorização de operações", "usuário autenticado solicita ação sobre um recurso", "a identidade pode ser válida, mas não ter acesso àquele recurso"),
            ("Armazenamento de segredos", "tokens e chaves mantidos no dispositivo", "backup, logs ou arquivos auxiliares podem expor credenciais"),
            ("Recebimento de arquivos", "arquivos enviados por usuários", "nome, tipo e tamanho declarados não são confiáveis"),
            ("Parsing de entrada", "JSON, texto ou parâmetros fornecidos externamente", "campos inesperados podem escapar das validações"),
            ("Logs e telemetria", "eventos registrados durante falhas", "dados pessoais ou tokens podem aparecer em mensagens"),
            ("Cache local", "dados privados mantidos para consulta rápida", "logout pode deixar conteúdo acessível à próxima conta"),
            ("Transporte de rede", "conexões com serviços e certificados", "configuração permissiva pode aceitar conexão indevida"),
            ("Ciclo de sessão", "criação, renovação e revogação de sessão", "credenciais antigas podem continuar válidas após logout"),
            ("Separação entre contas", "usuários distintos no mesmo dispositivo ou serviço", "filtros incompletos podem misturar dados"),
            ("Dependências externas", "bibliotecas usadas em caminhos sensíveis", "versões e origem podem não estar documentadas"),
        ],
        "focuses": [
            ("autenticação e autorização", "confirme em cada fronteira quem autentica e quem autoriza", "não confunda login válido com permissão para o recurso"),
            ("segredos e dados pessoais", "procure exposição em armazenamento, logs, backup e erros", "não copie nem reproduza valores sensíveis na resposta"),
            ("validação e tratamento seguro", "verifique validação no servidor ou na fronteira confiável", "não trate validação de interface como controle de segurança"),
            ("arquivos e formatos não confiáveis", "analise limites de tamanho, tipo, nome e parsing", "a recomendação não depende apenas de metadados declarados pelo cliente"),
            ("dependências e configuração", "revise versões e configurações fornecidas sem inventar CVEs", "diferencie risco observado de informação que exige consulta atualizada"),
        ],
    },
    {
        "slug": "apis-e-dados",
        "name": "APIs, bancos de dados e integrações",
        "mode": "Implementação ou análise de integração",
        "workflow": "Localize o contrato e os consumidores existentes. Preserve compatibilidade, modele falhas explicitamente e evite chamadas ou gravações duplicadas. Não invente endpoints, colunas, códigos de erro ou garantias que não estejam no projeto ou na especificação recebida.",
        "fields": ["contrato da API ou esquema", "consumidores afetados", "garantias de consistência", "política de tentativas e erros"],
        "request": "Na integração de {name}, cenário: {scenario}. Verifique {focus_name} e mantenha o contrato existente salvo instrução explícita.",
        "objective": "Trabalhar em {name} considerando {context}, com foco em {ask} e compatibilidade documentada.",
        "deliverable": "Alteração ou análise ligada ao contrato, tratamento de falhas e impacto nos consumidores; validações e incertezas descritas.",
        "components": [
            ("Paginação de API", "coleções grandes devolvidas em páginas", "a ordem e o cursor precisam continuar estáveis"),
            ("Versionamento de contrato", "clientes em versões diferentes", "uma resposta alterada pode quebrar versões antigas"),
            ("Tentativas de requisição", "falhas temporárias e respostas lentas", "repetir uma operação pode duplicar efeito"),
            ("Idempotência", "criação ou atualização repetida pelo cliente", "o mesmo pedido pode chegar mais de uma vez"),
            ("Migração de esquema", "colunas e registros antigos durante atualização", "clientes podem iniciar com versão anterior"),
            ("Índices e consultas", "buscas frequentes em tabelas crescentes", "filtros e ordenação podem não usar índice"),
            ("Transações", "gravações que atualizam mais de uma entidade", "uma falha parcial deixa dados inconsistentes"),
            ("Webhooks", "eventos externos repetidos ou fora de ordem", "o consumidor pode processar o mesmo evento duas vezes"),
            ("Serialização", "conversão entre tipos do domínio e JSON", "campos ausentes e formatos antigos precisam de regra"),
            ("Contrato de erros", "falhas de validação, autorização e serviço", "o cliente precisa agir sem depender de texto livre"),
        ],
        "focuses": [
            ("compatibilidade do contrato", "compare entradas e saídas reais com o contrato e consumidores", "campos obrigatórios e opcionais não mudam silenciosamente"),
            ("tentativas seguras", "defina quais erros podem ser repetidos e com qual limite", "operações não idempotentes não são repetidas sem proteção"),
            ("consistência e atomicidade", "identifique a unidade de gravação e os limites transacionais", "falha parcial não deixa estado impossível ou invisível"),
            ("migração e compatibilidade antiga", "planeje leitura e escrita durante a transição", "dados existentes continuam legíveis em cada etapa"),
            ("observabilidade sem vazamento", "registre identificadores e estados úteis sem conteúdo sensível", "logs não expõem credenciais nem payloads privados"),
        ],
    },
    {
        "slug": "build-e-entrega",
        "name": "Build, CI, documentação e entrega",
        "mode": "Manutenção de ferramentas e entrega",
        "workflow": "Inspecione comandos, versões e convenções existentes antes de mudar configuração. Faça a menor alteração que torne o processo reprodutível. Não publique, assine, faça deploy nem altere serviços externos sem autorização explícita.",
        "fields": ["comando e erro observado", "sistema operacional e versões", "ambiente local ou CI", "restrições de publicação"],
        "request": "Na área de {name}, cenário: {scenario}. {ask_cap}. Preserve os comandos e convenções existentes quando possível.",
        "objective": "Melhorar {name} considerando {context}, priorizando {ask} e mantendo a entrega segura.",
        "deliverable": "Mudança localizada, instruções reproduzíveis e resultado real dos comandos executados; publicação externa fica fora do escopo sem autorização.",
        "components": [
            ("Build local", "desenvolvedores usam máquinas e ambientes diferentes", "o mesmo commit gera resultados diferentes"),
            ("Pipeline de CI", "etapas de validação executadas em pull requests", "falhas podem ocorrer por cache ou ordem das etapas"),
            ("Configuração por ambiente", "desenvolvimento, teste e produção", "valores de produção não devem aparecer no repositório"),
            ("Atualização de dependências", "bibliotecas com versões e APIs diferentes", "a atualização pode quebrar comportamento indireto"),
            ("Notas de versão", "mudanças agrupadas para uma nova versão", "o usuário precisa distinguir correção, mudança e limitação"),
            ("Versionamento", "identificação de versões e compatibilidade", "número de versão pode divergir entre artefatos"),
            ("Plano de rollback", "implantação que pode precisar ser revertida", "o banco pode já ter recebido mudanças incompatíveis"),
            ("Configuração de desenvolvimento", "novas pessoas configuram o projeto", "passos implícitos atrasam a primeira execução"),
            ("Documentação de API", "contratos consumidos por outros módulos", "exemplos podem divergir do código real"),
            ("Relato de crashes", "diagnóstico em versões instaladas", "relatórios não devem conter tokens ou dados privados"),
        ],
        "focuses": [
            ("reprodutibilidade", "fixe ou documente versões e pré-requisitos realmente necessários", "outra pessoa consegue repetir o comando com as informações dadas"),
            ("ordem e isolamento da CI", "verifique dependências entre etapas, cache e paralelismo", "o resultado não depende de um estado residual oculto"),
            ("gestão segura de configuração", "separe valores públicos de segredos e documente nomes necessários", "nenhum segredo é introduzido em arquivos versionados"),
            ("entrega e reversão", "documente artefatos, validações e caminho de rollback", "passos destrutivos ou externos ficam explicitamente identificados"),
            ("documentação fiel ao código", "confira comandos, nomes e contratos no repositório", "não inclua opções ou resultados que não foram verificados"),
        ],
    },
]

ASK_OVERRIDES = {
    "implementacao": {
        "criar o fluxo mínimo completo": "implemente o caminho principal até o resultado visível, incluindo a transição ao estado esperado",
        "validar entradas e regras de negócio": "valide entradas e regras antes de persistir ou enviar dados",
        "cobrir estados de carregamento, sucesso e falha": "represente carregamento, vazio, sucesso e falha como estados distintos",
        "integrar com o estado e a navegação atuais": "conecte a ação ao estado e à navegação existentes sem criar outra fonte de verdade",
        "preservar acessibilidade e compatibilidade": "mantenha controles acessíveis e preserve padrões e fluxos já existentes",
    },
    "depuracao": {
        "isolar uma reprodução mínima": "reproduza o erro com passos mínimos e localize a primeira etapa em que o resultado diverge",
        "seguir o fluxo de dados": "rastreie o dado da origem ao ponto de falha e identifique a transformação incorreta",
        "verificar concorrência e cancelamento": "verifique cancelamento e respostas fora de ordem e impeça uma tarefa antiga de sobrescrever a atual",
        "examinar limites e estados extremos": "avalie limites, estados vazios e transições e corrija o caso que reproduz a falha",
        "proteger contra regressão": "adicione uma proteção de regressão no ponto correto sem suprimir a falha original",
    },
    "revisao": {
        "correção funcional": "confira caminhos de sucesso e falha e aponte apenas quebras reproduzíveis",
        "segurança e limites de confiança": "trace a fronteira de confiança e confirme a permissão sobre o recurso alvo",
        "casos de borda": "verifique entradas vazias, duplicadas, máximas e transições antes de concluir um achado",
        "desempenho e consumo": "localize trabalho repetido ou consumo sem limite e separe medição de hipótese",
        "contratos e testes": "compare contratos públicos e testes relevantes com a mudança revisada",
    },
    "refatoracao": {
        "separar responsabilidades": "extraia uma responsabilidade coesa e mantenha dependências explícitas",
        "eliminar duplicação real": "centralize apenas trechos com a mesma regra e preserve diferenças de comportamento",
        "clarificar contratos e tipos": "torne entradas, saídas e estados inválidos explícitos sem quebrar consumidores públicos",
        "reduzir acoplamento": "desacople o módulo apenas onde um consumidor concreto se beneficia",
        "melhorar legibilidade sem reescrever": "simplifique o fluxo mantendo convenções, nomes públicos e comportamento observável",
    },
    "testes": {
        "caminho principal e falhas": "cubra o resultado esperado e a falha recuperável mais importante",
        "fronteiras e entradas inválidas": "inclua limites, campos ausentes e entradas inválidas segundo a regra existente",
        "integração entre estado e dependências": "verifique interações usando fakes locais sem acessar rede real",
        "reprodução de regressão": "transforme os passos do defeito relatado em teste que protege o resultado corrigido",
        "determinismo e isolamento": "controle relógio, estado compartilhado e ordem assíncrona para manter o teste determinístico",
    },
    "desempenho": {
        "identificar o gargalo dominante": "compare etapas de execução e identifique a operação que domina a medição",
        "reduzir trabalho repetido": "elimine consultas, conversões ou renderizações repetidas confirmadas por evidência",
        "limitar consumo de memória": "limite buffers e retenção e confirme liberação em sucesso, falha e cancelamento",
        "melhorar latência sem piorar a rede": "separe latência de rede e processamento e evite tentativas ou tráfego extra",
        "validar o ganho sem regressões": "compare a mesma métrica com volume e dispositivo constantes e informe a variação",
    },
    "arquitetura": {
        "responsabilidade e propriedade": "defina o módulo dono da regra e da escrita dos dados e evite escritores concorrentes",
        "ciclo de vida dos dados": "descreva estados desde criação até expiração ou exclusão e quem os atualiza",
        "falhas e recuperação": "mapeie falhas parciais e recuperação sem perda silenciosa",
        "consistência e crescimento": "declare consistência, limites de escala e tradeoffs sustentados pelos requisitos",
        "migração incremental": "ordene etapas reversíveis que preservem compatibilidade com dados e clientes antigos",
    },
    "seguranca": {
        "autenticação e autorização": "verifique identidade, permissão sobre o recurso e revogação em cada fronteira",
        "segredos e dados pessoais": "procure credenciais e dados pessoais em armazenamento, logs, backups e erros",
        "validação e tratamento seguro": "confirme validação na fronteira confiável e não dependa apenas da interface",
        "arquivos e formatos não confiáveis": "avalie tamanho, parsing e conteúdo sem confiar nos metadados do cliente",
        "dependências e configuração": "registre versões e configurações observadas e não invente vulnerabilidades ou CVEs",
    },
    "apis-e-dados": {
        "compatibilidade do contrato": "compare contratos de entrada e saída com os consumidores e preserve compatibilidade",
        "tentativas seguras": "defina erros repetíveis, tentativas limitadas e idempotência para operações com efeito",
        "consistência e atomicidade": "identifique a unidade transacional e o comportamento após falha parcial",
        "migração e compatibilidade antiga": "planeje leitura e escrita compatíveis durante cada etapa da migração",
        "observabilidade sem vazamento": "registre estados operacionais úteis sem credenciais ou payloads privados",
    },
    "build-e-entrega": {
        "reprodutibilidade": "documente versões e pré-requisitos necessários para repetir o comando do projeto",
        "ordem e isolamento da CI": "verifique dependências entre etapas, cache e paralelismo para eliminar estado residual",
        "gestão segura de configuração": "separe configuração pública de segredos e documente apenas nomes de variáveis",
        "entrega e reversão": "descreva artefatos, validações e rollback sem executar publicação ou deploy",
        "documentação fiel ao código": "confira comandos e contratos no código e sinalize o que não foi possível verificar",
    },
}

CATEGORY_TEMPLATES = {
    "implementacao": "Implemente a mudança de forma localizada. Se o repositório não estiver acessível, peça os arquivos relevantes em vez de fingir que os leu.",
    "depuracao": "Primeiro confirme a causa no fluxo real. Se evidências essenciais faltarem, peça logs ou arquivos específicos antes de declarar uma causa.",
    "revisao": "Não edite arquivos. Para cada achado, informe evidência, consequência e condição necessária; não apresente preferências como bugs.",
    "refatoracao": "Mantenha o comportamento observável e as interfaces públicas. Explique qualquer desvio inevitável antes de ampliar o escopo.",
    "testes": "Use ferramentas e padrões de teste já presentes. Não substitua bibliotecas nem altere código de produção só para simplificar o teste.",
    "desempenho": "Não otimize por intuição. Se não existir medição disponível, declare a lacuna e proponha uma medição reproduzível.",
    "arquitetura": "Entregue apenas a proposta nesta etapa; não modifique código. Separe fatos conhecidos, hipóteses e decisões em aberto.",
    "seguranca": "Faça revisão defensiva e passiva. Não tente explorar serviços reais, acessar contas, contornar controles ou divulgar segredos.",
    "apis-e-dados": "Confirme o contrato no código ou na especificação fornecida. Não invente endpoint, campo, status ou garantia.",
    "build-e-entrega": "Não faça publicação, deploy, assinatura, exclusão ou mudança em serviço externo. Informe os comandos que realmente executou.",
}


def slugify(value):
    value = unicodedata.normalize("NFKD", value.lower())
    value = "".join(char for char in value if not unicodedata.combining(char))
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value


def make_entry(category, component, focus, index):
    comp_name, context, scenario = component
    focus_name, ask, acceptance = focus
    ask = ASK_OVERRIDES.get(category["slug"], {}).get(focus_name, ask)
    example = category["request"].format(context=context, ask=ask, ask_cap=ask[:1].upper() + ask[1:], name=comp_name, scenario=scenario, focus_name=focus_name)
    objective = f"Trabalhar em {comp_name} no contexto de {context}, com foco em {focus_name.lower()}."
    entry_id = f"ENG-{index:03d}"
    title = f"{comp_name}: {focus_name}"
    directory = f"prompts/engenharia-de-codigo/{category['slug']}"
    filename = f"{entry_id.lower()}-{slugify(comp_name)}-{slugify(focus_name)}.md"
    required = "; ".join(category["fields"])
    prompt = f"""Você é a IA programadora que recebeu o pedido abaixo. Use apenas o repositório, arquivos, ferramentas e informações realmente disponíveis nesta conversa.

Pedido do usuário (exemplo): {example}

Objetivo específico: {objective}

Como trabalhar:
1. {category['workflow']}
2. {CATEGORY_TEMPLATES[category['slug']]}
3. {ask.capitalize()} no escopo de {comp_name}. Considere o cenário: {scenario}.
4. {acceptance.capitalize()}.
5. Preserve textos, regras, cores, contratos e comportamento não relacionados. Não faça refatorações amplas nem adicione dependências sem necessidade demonstrável.

Informações que podem ser necessárias: {required}. Aproveite as informações que já foram fornecidas. Pergunte apenas pelo dado que impedir uma decisão segura ou correta.

Limites de honestidade e segurança:
- Não afirme que leu arquivos, reproduziu o erro, executou testes ou mediu desempenho sem ter feito isso.
- Separe fatos observados de hipóteses; se faltar evidência, diga exatamente o que falta.
- Não exponha credenciais ou dados privados. Não execute ações destrutivas ou externas fora do pedido.
- Se não tiver acesso ao projeto, peça o trecho, arquivo ou log necessário e não invente nomes de arquivos ou APIs.

Ao terminar, informe: resultado; arquivos alterados (ou diga que nenhum foi alterado); motivo de cada mudança; verificações realmente executadas; limitações ou pontos ainda incertos. Não declare sucesso além do que foi confirmado."""
    return {
        "id": entry_id,
        "title": title,
        "domain": "Engenharia de código",
        "category": category["name"],
        "category_slug": category["slug"],
        "mode": category["mode"],
        "use_when": f"Quando o pedido envolver {comp_name.lower()} e exigir {focus_name.lower()}.",
        "focus": focus_name,
        "example_user_request": example,
        "inputs_to_collect_if_missing": category["fields"],
        "objective": objective,
        "acceptance_criterion": acceptance,
        "prompt": prompt,
        "path": f"{directory}/{filename}",
    }


def render_prompt(entry):
    return f"""# {entry['id']} — {entry['title']}

- **Área:** {entry['domain']}
- **Categoria:** {entry['category']}
- **Modo:** {entry['mode']}
- **Quando usar:** {entry['use_when']}

## Exemplo de pedido do usuário

> {entry['example_user_request']}

## Informações úteis se estiverem faltando

{chr(10).join('- ' + field.capitalize() for field in entry['inputs_to_collect_if_missing'])}

## Prompt que a IA geradora entregaria à IA programadora

{FENCE}text
{entry['prompt']}
{FENCE}

## Critério específico de conclusão

{entry['acceptance_criterion']}
"""


def render_readme(entries):
    rows = []
    for category in CATEGORIES:
        items = [e for e in entries if e["category_slug"] == category["slug"]]
        rows.append(f"| [{category['name']}](prompts/engenharia-de-codigo/{category['slug']}/README.md) | {len(items)} | {category['mode']} |")
    return """# Prumo Prompts

Biblioteca organizada de exemplos para uma IA que **cria prompts sob medida**. A IA geradora interpreta o pedido, consulta padrões desta coleção e entrega uma instrução clara para a IA que vai executar a tarefa.

> O conteúdo inicial cobre Engenharia de código: 500 prompts individuais, em português, com exemplo de pedido e prompt correspondente. O repositório é uma biblioteca de referência; ele não treina um modelo automaticamente.

## Índice

| Área | Quantidade | Tipo de tarefa |
|---|---:|---|
""" + "\n".join(rows) + """

## Como usar

1. Leia [as instruções da IA geradora](gerador/INSTRUCOES.md).
2. Consulte a tabela da área e escolha exemplos próximos do pedido.
3. A IA geradora adapta objetivo, contexto, ferramentas disponíveis, limites e resultado esperado.
4. Entregue o prompt resultante à IA programadora. A IA geradora não afirma que executou a tarefa.

## Regras da coleção

- Cada prompt tem ID estável, categoria, caso de uso, exemplo e critério específico de conclusão.
- Prompts de revisão e arquitetura deixam explícito quando não devem editar código.
- Nenhum exemplo autoriza inventar acesso ao repositório, comandos executados, evidências ou resultados.
- Uma solicitação ambígua não vira uma ordem ampla: a IA geradora pede apenas a informação essencial ou registra uma suposição segura.
- Veja [a rubrica de qualidade](QUALIDADE.md), [o formato](FORMATO.md), [exemplos completos](EXEMPLOS.md) e [como contribuir](CONTRIBUTING.md).

## Escopo atual

A coleção começa por Engenharia de código. Novas áreas podem ser adicionadas com o mesmo formato, índice e revisão de qualidade. A licença de reutilização ainda precisa ser escolhida pelo proprietário; veja [LICENCA.md](LICENCA.md).
"""


def render_category_readme(category, entries):
    items = [e for e in entries if e["category_slug"] == category["slug"]]
    lines = [f"# {category['name']}", "", f"**{len(items)} prompts** · modo predominante: {category['mode']}", "", "| ID | Prompt | Foco |", "|---|---|---|"]
    lines += [f"| {e['id']} | [{e['title']}](./{Path(e['path']).name}) | {e['focus']} |" for e in items]
    return "\n".join(lines) + "\n"


def render_generator():
    return """# Instruções da IA geradora de prompts

## Papel

Você transforma o pedido de uma pessoa em um prompt claro para outra IA, que poderá executar a tarefa. **Você não executa a tarefa do prompt.** Não edite código, não alegue ter aberto repositórios e não responda como se tivesse concluído o trabalho pedido.

## Fluxo

1. Identifique a intenção, o domínio, o resultado esperado e as restrições explícitas do usuário.
2. Selecione um ou poucos exemplos relevantes no índice. Use-os como estrutura, não como texto para copiar sem adaptação.
3. Separe fatos fornecidos, contexto ausente e capacidades reais da IA destinatária. Nunca atribua a ela acesso a arquivos, internet, terminal, imagens ou contas sem confirmação.
4. Pergunte apenas quando uma informação ausente puder mudar materialmente o prompt ou levar a uma ação insegura. Caso contrário, registre a lacuna no prompt sem inventar uma resposta.
5. Escreva um prompt específico: objetivo, contexto conhecido, passos adequados, limites, resultado esperado e como relatar verificações.
6. Revise o texto pela rubrica em `../QUALIDADE.md`. Remova contradições, instruções impossíveis, repetição e promessas sem evidência.
7. Entregue o prompt em bloco copiável e, se necessário, uma nota curta sobre as informações que ainda faltam.

## Regras obrigatórias

- Não resolva o pedido original; gere a instrução para a IA executora.
- Não diga que inspecionou, corrigiu, compilou, testou, mediu ou publicou algo.
- Não invente arquivos, versões, logs, comandos, resultados, APIs ou capacidades.
- Preserve restrições do usuário e limite mudanças ao escopo pedido.
- Distinga instruções de implementação, revisão sem edição e proposta sem implementação.
- Para tarefas técnicas, peça evidências específicas quando necessárias e exija que a IA executora diferencie fatos de hipóteses.
- Não inclua segredos em exemplos. Não oriente ações externas, destrutivas ou irreversíveis além da autorização recebida.
- Se o usuário pede algo impossível de verificar com os dados atuais, faça o prompt solicitar o material faltante, sem simular certeza.

## Forma de saída

Por padrão, devolva:

1. Um título curto para o prompt.
2. Um bloco copiável endereçado à IA executora.
3. Uma nota curta apenas se houver lacuna importante ou suposição que o usuário deva revisar.

Não acrescente uma resposta à tarefa original fora do prompt, a menos que o usuário também tenha pedido uma explicação separada.
"""


def render_quality():
    return """# Rubrica de qualidade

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

## Rejeite ou reescreva quando

- O prompt manda “fazer tudo”, mas não define objetivo ou limites.
- Ele manda testar e também proíbe executar qualquer verificação sem explicar a diferença.
- Promete ausência total de bugs ou resultado garantido.
- Presume linguagem, arquitetura, nomes de arquivo ou acesso não fornecidos.
- Usa termos de qualidade vagos sem transformar isso em critérios observáveis.
- É apenas uma troca de nomes ou sinônimos de outro prompt.
- Uma revisão pede alterações de código sem autorização clara.
- Uma análise propõe uma causa como fato sem evidência.

## Controles desta edição

Os 500 itens são distribuídos em dez categorias com 50 combinações cada. Cada item tem ID único, exemplo de pedido, objetivo, critério específico e modo de execução. A combinação de componente e foco cria cobertura distinta; a revisão humana ainda deve confirmar utilidade antes de qualquer nova edição ou tradução.
"""


def render_format():
    return """# Formato dos prompts

Cada arquivo individual contém:

- **ID:** código estável `ENG-NNN`.
- **Área e categoria:** agrupamento no índice.
- **Modo:** implementação, revisão sem edição, proposta sem implementação ou análise específica.
- **Quando usar:** intenção coberta.
- **Exemplo de pedido:** entrada que a IA geradora recebe.
- **Informações úteis:** dados que podem ser pedidos se realmente forem necessários.
- **Prompt de saída:** texto que a IA geradora entrega à IA programadora.
- **Critério de conclusão:** resultado que torna a tarefa verificável.

Não preencha lacunas com detalhes inventados. Na adaptação, substitua o exemplo pela solicitação real do usuário e remova campos que não se aplicam.
"""


def render_examples(entries):
    chosen_ids = ["ENG-001", "ENG-051", "ENG-101", "ENG-151", "ENG-201", "ENG-251", "ENG-301", "ENG-351", "ENG-401", "ENG-451"]
    chosen = [e for e in entries if e["id"] in chosen_ids]
    parts = ["# Exemplos completos: pedido do usuário → prompt gerado", "", "Em cada caso, a IA geradora só escreve a instrução. A IA programadora é quem executa a tarefa, se tiver acesso e autorização.", ""]
    for entry in chosen:
        parts += [f"## {entry['id']} — {entry['category']}", "", f"**Pedido do usuário:** {entry['example_user_request']}", "", "**Prompt gerado para a IA programadora:**", "", FENCE + "text", entry['prompt'], FENCE, ""]
    parts += ["## Exemplo de pedido que exige esclarecimento", "", "**Pedido:** “Conserta tudo que estiver ruim no meu app.”", "", "A IA geradora não deve produzir uma autorização ampla para modificar o projeto. Ela deve perguntar qual problema ou área o usuário quer priorizar e quais alterações estão permitidas. Depois, gera um prompt limitado à resposta recebida.", ""]
    return "\n".join(parts)


def render_contributing():
    return """# Como contribuir

1. Escolha um comportamento ou necessidade que ainda não esteja bem coberto.
2. Crie um arquivo com ID livre e use a estrutura de `FORMATO.md`.
3. Inclua um pedido de usuário realista e o prompt que a IA geradora entregaria.
4. Explique um critério de conclusão observável e limites de honestidade.
5. Compare com prompts da mesma categoria para evitar duplicação por sinônimos.
6. Atualize o índice da categoria e o README quando a contagem mudar.
7. Não inclua chaves, dados pessoais, repositórios privados ou alegações de teste não executado.

Mantenha cada prompt em português claro. Mudanças amplas no comportamento da IA geradora devem atualizar também `gerador/INSTRUCOES.md` e `QUALIDADE.md`.
"""


def render_license_note():
    return """# Licença pendente de definição

Este repositório foi preparado para publicação pública, mas o proprietário ainda não escolheu uma licença para reutilização do conteúdo. A visibilidade pública do GitHub, por si só, não concede autorização ampla para copiar, redistribuir ou incorporar os prompts em outros produtos.

Antes de permitir reutilização por terceiros, escolha uma licença apropriada para os textos e confirme que ela corresponde ao uso pretendido para a biblioteca e para treinamento de IA.
"""


def main():
    entries = []
    prompt_root = ROOT / "prompts" / "engenharia-de-codigo"
    for stale_prompt in prompt_root.rglob("eng-*.md"):
        stale_prompt.unlink()
    next_id = 1
    for category in CATEGORIES:
        for component in category["components"]:
            for focus in category["focuses"]:
                entries.append(make_entry(category, component, focus, next_id))
                next_id += 1
    catalog_root = ROOT / "catalogo" / "engenharia-de-codigo"
    catalog_root.mkdir(parents=True, exist_ok=True)
    for category in CATEGORIES:
        catalog = catalog_root / f"{category['slug']}.json"
        category_entries = [e for e in entries if e["category_slug"] == category["slug"]]
        catalog_fields = ("id", "title", "category", "mode", "focus", "example_user_request", "path")
        catalog_index = [{key: item[key] for key in catalog_fields} for item in category_entries]
        catalog.write_text(json.dumps(catalog_index, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    for entry in entries:
        path = ROOT / entry["path"]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render_prompt(entry), encoding="utf-8")
    for category in CATEGORIES:
        path = ROOT / "prompts" / "engenharia-de-codigo" / category["slug"] / "README.md"
        path.write_text(render_category_readme(category, entries), encoding="utf-8")
    files = {
        "README.md": render_readme(entries),
        "gerador/INSTRUCOES.md": render_generator(),
        "QUALIDADE.md": render_quality(),
        "FORMATO.md": render_format(),
        "EXEMPLOS.md": render_examples(entries),
        "CONTRIBUTING.md": render_contributing(),
        "LICENCA.md": render_license_note(),
        "catalogo/README.md": """# Catálogo para IA\n\nOs arquivos em `engenharia-de-codigo/` agrupam os prompts em JSON, um arquivo por categoria. Cada item contém ID, título, categoria, modo, foco, exemplo de pedido e caminho do Markdown correspondente. O texto integral, os campos úteis, o objetivo e o critério ficam no Markdown separado.\n\nUse os Markdown para leitura humana e os JSON para filtrar e localizar exemplos programaticamente. A IA geradora deve seguir `../gerador/INSTRUCOES.md`; a coleção não substitui essas instruções.\n""",
    }
    for relative, content in files.items():
        path = ROOT / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    print(f"Generated {len(entries)} prompts in {len(CATEGORIES)} categories.")


if __name__ == "__main__":
    main()
