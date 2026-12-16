# Workflow reutilizável do SLDC

Este workflow é orientado a gates, não a calendário. Uma demanda pode atravessar etapas em horas ou semanas; o que determina avanço é a evidência exigida, não o número do dia.

A unidade de governança é `Change`, não a issue, branch, commit ou PR. O modelo conceitual, suas entidades e regras de validade estão em [`docs/domain/change-data-model.md`](domain/change-data-model.md). Os gates G0–G8 são pontos procedurais de avaliação; não substituem as máquinas de estado independentes da Change, dos controles, do conhecimento e da autoridade.

O intake pode começar como investigação `exploratory`. Quando o trabalho passar a uma entrega compartilhada, a promoção cria uma nova Change `delivery` vinculada por `derived_from`; não converte a investigação original in-place. Uma Change exploratória pode ser encerrada sem integração, preservando seus registros.

## Visão do fluxo

```mermaid
flowchart TD
    A[Entrada da demanda] --> B[Enquadrar problema e valor]
    B --> C[Entender domínio e restrições]
    C --> D[Desenhar fronteiras e risco]
    D --> E[Definir critérios e testes]
    E --> F[Preparar sandbox e escopo do agente]
    F --> G[Implementar em fatias pequenas]
    G --> H[Validar qualidade e segurança]
    H --> I{Gates aprovados?}
    I -- Não --> G
    I -- Sim --> J[Revisão humana]
    J --> K{Aceita?}
    K -- Não --> G
    K -- Sim --> L[Merge e staging]
    L --> M[Gate de release]
    M --> N[Deploy controlado]
    N --> O[Observar, aprender e atualizar contexto]
```

## G0 — Intake: vale resolver?

**Entrada:** ideia, incidente, solicitação, oportunidade ou obrigação.

**Ferramenta:** issue/work item no repositório de produto.

**Registrar:**
- problema observado, sem pular direto para uma solução;
- quem é afetado e em qual contexto;
- resultado esperado e como será reconhecido;
- impacto de não fazer;
- urgência, restrições e modo (Entrega ou Aprendizagem);
- responsável pela decisão.

**Gate de saída:** existe problema e resultado compreensíveis. Itens sem objetivo, dono ou critério de decisão não entram em implementação.

## G1 — Descoberta: entender o sistema real

**Ferramentas:** código e testes existentes, logs permitidos, documentação do domínio, mapa de integrações, ambiente sandbox e conversa com responsáveis pelo processo.

**Atividades:**
1. localizar o comportamento e o fluxo de dados atuais;
2. identificar atores, regras, estados, dados sensíveis e integrações;
3. separar fatos, inferências e lacunas;
4. verificar se a mudança afeta API pública, banco, autenticação, autorização, pagamentos, dados pessoais ou processos críticos;
5. identificar requisitos não funcionais relevantes.

**Gate de saída:** o problema está localizado e as incertezas que alterariam a solução estão resolvidas ou explicitamente assumidas.

## G2 — Design: definir o esqueleto

**Ferramentas:** diagrama simples, mapa de contexto, ADR quando necessário e template de work item.

**Atividades:**
- definir fronteira da mudança e contratos;
- identificar componentes que mudam e os que não devem mudar;
- decidir modelo de dados, estados, integrações e tratamento de falhas;
- escolher solução proporcional;
- registrar alternativas descartadas quando a decisão for relevante;
- definir plano de rollback ou compatibilidade se a mudança afetar dados e interfaces.

Não é obrigatório criar ADR para cada alteração. Registre quando a decisão tiver custo de reversão, impacto transversal ou risco significativo.

**Gate de saída:** existe plano técnico compreensível, limitado e aprovado de acordo com o risco.

## G3 — Contrato: definir como provar

**Ferramentas:** test runner nativo, testes de unidade/integração/contrato/E2E e mocks.

**Atividades:**
1. converter critérios de aceitação em cenários;
2. cobrir caminho normal, limites e falhas;
3. identificar o que precisa ser isolado com fake/mock e o que precisa ser testado de verdade;
4. escrever o teste antes do código para comportamento novo ou corrigido;
5. executar o teste e observar a falha esperada (red);
6. evitar testes tautológicos ou acoplados à implementação.

**Gate de saída:** os testes expressam o comportamento desejado e falham antes da implementação pela razão esperada. Para alterações não comportamentais (por exemplo, documentação), registrar por que TDD não se aplica.

## G4 — Execução: agente como par de programação

**Ferramentas:** agente de código em CLI ou IDE, Git, terminal, sandbox, instruções do repositório e skills aprovadas.

**Ciclo por fatia:**
1. fornecer um único objetivo, contexto necessário, arquivos relevantes, limites e critério de aceitação;
2. pedir plano curto antes de editar;
3. revisar o plano quando o risco justificar;
4. implementar apenas a menor fatia que satisfaça o cenário;
5. rodar testes próximos da mudança;
6. inspecionar diff, falhas e efeitos colaterais;
7. repetir até completar os critérios.

O agente não recebe uma solicitação vaga para "fazer o sistema". O responsável conduz o trabalho e pode rejeitar uma proposta sem transferir a decisão ao modelo.

**Gate de saída:** a mudança está limitada, explicável e coberta por evidência local.

## G5 — Verificação: qualidade e segurança

**Ferramentas:** formatter, linter, type checker, testes, análise estática, scanner de segredos, auditoria de dependências e, quando aplicável, scanner de container/infraestrutura.

**Verificações mínimas conforme stack:**
- formatação e lint;
- checagem de tipos ou compilação;
- testes unitários e de integração relevantes;
- testes de contrato e E2E quando a superfície exigir;
- scanner de segredos;
- análise de vulnerabilidades em código e dependências;
- build reproduzível.

Falhas não são ignoradas para "destravar" o merge. Exceções precisam de motivo, responsável, escopo e prazo de correção.

**Gate de saída:** checks obrigatórios passam ou há uma exceção formal aceita por quem responde pelo risco.

## G6 — Revisão humana: aceitar a mudança

O revisor examina:
- aderência ao problema e aos critérios;
- correção do domínio e dos contratos;
- consistência com arquitetura e convenções;
- riscos de segurança, privacidade e operação;
- legibilidade, manutenção e tamanho do diff;
- testes e evidência de execução;
- documentação atualizada;
- rollback e impacto em dados, quando pertinente.

A aprovação de um agente não substitui a revisão humana. A revisão automatizada é uma segunda verificação, não a autoridade final.

**Gate de saída:** um responsável aceita o diff e autoriza o merge.

## G7 — Release: publicar com controle

**Ferramentas:** GitHub Actions ou CI equivalente, registry, ambiente de staging, gestão de secrets e mecanismo de rollback.

Antes de produção:
- build e artefato identificáveis;
- testes e scanners da branch aprovados;
- migrações revisadas e ensaiadas em staging;
- backup e restauração verificados quando dados podem ser afetados;
- configuração e secrets provisionados fora do agente;
- estratégia de observação e rollback definida;
- pessoa responsável pela liberação identificada.

Deploy em produção é um ato controlado. Não é consequência automática de o agente terminar a implementação.

## G8 — Operação e feedback

**Ferramentas:** logs estruturados, métricas, alertas, tracing quando necessário, registro de incidentes e runbooks.

Após a mudança:
- observar comportamento e indicadores ligados ao objetivo;
- verificar erros, latência, custo e efeitos colaterais;
- comparar resultado real com hipótese;
- reverter quando critérios de segurança ou saúde do serviço forem violados;
- registrar aprendizado durável, sem guardar transcrições inteiras como memória operacional.

## Definition of Ready

Uma demanda está pronta para implementação quando:
- problema e resultado estão definidos;
- responsável pela decisão está identificado;
- escopo e não-escopo estão explícitos;
- critérios de aceitação são verificáveis;
- domínio, dados e integrações relevantes foram identificados;
- riscos e permissões necessárias foram classificados;
- estratégia de teste foi definida.

## Definition of Done

Uma mudança está concluída quando:
- critérios de aceitação foram verificados;
- testes pertinentes passam;
- lint, tipos, build e scanners obrigatórios passam;
- revisão humana foi aprovada;
- documentação e runbooks afetados foram atualizados;
- artefato e commit podem ser rastreados;
- release/rollback estão preparados quando aplicável;
- riscos residuais e validações não executadas foram declarados.

## Atalho permitido para mudanças pequenas

Para typo, documentação, configuração não executável ou alteração trivial de baixo risco, as etapas podem ser condensadas. O responsável registra por que o fluxo completo não se aplica. Mudanças em autenticação, autorização, dados pessoais, dinheiro, criptografia, infraestrutura, migrações ou produção nunca são classificadas como triviais apenas pelo tamanho do diff.


## Segurança transversal aos gates

A segurança acompanha o fluxo, em vez de ser concentrada em G5. O perfil R0–R3 e os controles correspondentes estão definidos em `docs/security-lifecycle.md`.

- **G1/G2:** identificar ativos, dados, atores e fronteiras; para R2/R3, registrar ameaças relevantes, contratos, schemas, permissões e controles antes da implementação.
- **G3/G4:** incluir cenários negativos, autorização e entradas inválidas nos testes; usar secret scanning local e sandbox apropriado. Hooks locais são conveniência, não barreira única.
- **G5:** executar secret scanning, SAST, SCA, testes de contrato e scans de IaC/container conforme stack e risco. Findings são triados e vinculados ao commit.
- **G7:** verificar SBOM, proveniência e assinatura quando a distribuição e a ameaça justificarem; staging usa secrets separados e pode receber DAST dentro de escopo autorizado.
- **G8:** manter logs estruturados com redaction, auditoria, alertas e resposta a incidentes conforme criticidade. WAF, RASP e runtime monitoring são condicionais.

Não exija ferramentas ou etapas que não correspondam à arquitetura real. O gate exige evidência do controle necessário, não a presença de uma marca específica.


## Prompts por gate

Para condução assistida por modelo, use o catálogo [prompts/README.md](../prompts/README.md) e o [orquestrador SLDC](../prompts/sldc/00-orchestrator.md). Os prompts G0–G8 detalham entradas, instruções, contrato de saída, critérios de gate e condições de parada. Eles não substituem este workflow nem concedem permissões.


## Fluxo operacional e composição de skills

Os gates G0–G8 descrevem o ciclo completo, mas não obrigam cada solicitação a percorrer todas as etapas. O roteador seleciona o menor caminho suficiente:

- Ideia ambígua: grilling e modelagem de domínio.
- Decisões resolvidas: spec.
- Trabalho multi-sessão: tickets verticais e dependências.
- Implementação: TDD em seams acordados.
- Revisão: Standards e Spec em eixos separados.
- Encerramento: retro baseada em evidências.

O catálogo e as regras de invocação estão em [skills/README.md](../skills/README.md). Os prompts G0–G8 enquadram gates; as skills são a fonte canônica dos procedimentos especialistas.
