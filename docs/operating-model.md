# Modelo operacional

## Objetivo

O SLDC precisa reduzir a distância entre intenção, decisão, implementação e resultado observado. Seu controle principal não é a quantidade de cerimônias nem a quantidade de código produzido: é a capacidade de entregar mudanças corretas, seguras e reversíveis sem perder o domínio do sistema.

O modelo combina engenharia tradicional, testes automatizados, revisão humana e agentes de código. O agente acelera o trabalho dentro de limites definidos; não assume a responsabilidade por produto, risco ou operação.

## Princípios

### 1. Decisão antes da execução

Uma demanda começa com um problema, um usuário ou processo afetado, um resultado esperado e restrições. A equipe define o que precisa ser verdade antes de pedir que um agente escreva código.

A especificação é suficiente para orientar e verificar a mudança, não precisa descrever antecipadamente cada linha ou duplicar a implementação. O código, os testes e os contratos executáveis permanecem como evidência primária do comportamento.

### 2. Domínio antes da tecnologia

Antes de escolher arquitetura e stack, identifique:
- atores e responsabilidades;
- conceitos e regras de negócio;
- dados sensíveis e sua classificação;
- eventos e transições de estado;
- integrações e dependências externas;
- fronteiras de confiança;
- requisitos de disponibilidade, desempenho, auditoria e recuperação.

Uma tecnologia só é escolhida quando existe uma necessidade concreta que ela atende melhor que alternativas mais simples.

### 3. Proporcionalidade arquitetural

A arquitetura deve ser a menor estrutura que preserve as qualidades exigidas pelo domínio. Não introduza microserviços, filas, event sourcing, múltiplos bancos, camadas ou padrões por antecipação.

A complexidade é uma dívida operacional: aumenta testes, deploys, observabilidade, coordenação e conhecimento necessário para manutenção.

### 4. Teste como contrato de mudança

Para comportamento novo ou corrigido, escreva cenários verificáveis antes da implementação sempre que tecnicamente possível. O teste precisa expressar o comportamento esperado, não repetir a lógica da implementação.

A suíte é uma rede de segurança para humanos e agentes. Sem testes, uma mudança é uma aposta. Testes não provam ausência de defeitos; combinam-se com revisão, análise estática, segurança e observação em execução.

### 5. Agentes com contexto e limites

Agentes devem operar com contexto versionado, tarefas pequenas, ferramentas conhecidas e permissões mínimas. Um agente pode propor e executar uma mudança no workspace permitido; decisões sensíveis e publicação exigem gate humano ou política automatizada aprovada.

### 6. Segurança no desenho

Não se confia na intenção do agente ou no texto de um prompt como barreira de segurança. O ambiente limita o impacto possível: arquivos permitidos, processo sem privilégios, rede controlada, segredos ausentes, recursos limitados e recuperação independente.

### 7. Entrega reproduzível

O repositório precisa permitir que outra máquina execute a validação e produza artefatos com origem conhecida. CI, testes, scanners e release automatizado são partes do sistema de entrega.

### 8. Feedback curto

Reduza o tempo entre formular uma hipótese, implementá-la, testá-la e observar o resultado. Uma demanda grande deve ser dividida em fatias pequenas que possam ser revisadas e revertidas.

### 9. Evidência acima de confiança

"Funcionou na minha máquina", "o agente disse que passou" e "o scanner não apontou nada" não são evidência suficiente isoladamente. Registre comando, ambiente, resultado, limites e o que não foi verificado.

### 10. Aprendizado sem contaminar produção

Experimentos podem aceitar ferramentas novas e arquiteturas alternativas. Eles devem ser isolados dos sistemas de entrega até que uma avaliação documentada justifique a adoção.

## Modos de execução

| Modo | Objetivo | Escolhas permitidas | Condição para adoção em produção |
|---|---|---|---|
| Entrega | Resolver problema real com responsabilidade operacional | Preferir stack conhecida, dependências mantidas e mudanças reversíveis | Testes, revisão, segurança, operação e aprovação |
| Aprendizagem | Testar hipótese, tecnologia ou capacidade | Experimentação ampla dentro do sandbox | Avaliação objetiva, plano de migração e decisão explícita |

O modo é declarado no work item. Não se deve usar uma funcionalidade crítica de produção como laboratório inadvertido.

## Estados de evidência

Use estes estados nas decisões e nos relatórios:
- **Confirmado:** verificado por fonte, teste ou execução identificável.
- **Inferido:** conclusão plausível, mas ainda não verificada.
- **Assumido:** hipótese adotada para avançar, com responsável e prazo de revisão.
- **Pendente:** informação ou validação ainda necessária.
- **Rejeitado:** alternativa avaliada e descartada, com motivo.

Não transforme inferência em fato ao resumir contexto para um agente ou atualizar documentação.

## Responsabilidades

| Atividade | Agente pode executar | Responsável humano |
|---|---|---|
| Ler repositório e mapear código | Sim, no escopo permitido | Define o escopo |
| Propor domínio e arquitetura | Sim, como análise | Decide e aprova |
| Escrever testes e implementação | Sim, em workspace isolado | Define aceitação e revisa |
| Rodar lint, testes e scanners | Sim | Interpreta exceções e aceita risco |
| Alterar dependências e contratos | Propor; executar conforme política | Aprova impacto |
| Mudar permissões ou infraestrutura | Não por padrão | Aprova explicitamente |
| Fazer deploy de produção | Não | Libera por processo controlado |
| Responder por incidentes e dados | Não | Dono operacional do sistema |
