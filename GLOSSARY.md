# Glossário do Engineering Systems Library

Este arquivo contém somente linguagem de domínio compartilhada. Decisões de implementação pertencem a ADRs; procedimentos pertencem a skills; regras normativas pertencem a contratos aprovados.

## Termos

**SLDC (Software Lifecycle Development & Control)**  
Ciclo que governa a engenharia do software: intake, descoberta, arquitetura, contratos, testes, implementação, revisão, release e operação.

**ALDC (Agent Lifecycle Development & Control)**  
Ciclo que governa o agente como unidade operacional versionada: missão, identidade, autonomia, contexto, capacidades, avaliação, release, operação, suspensão e aposentadoria.

**Gate**  
Condição verificável que precisa ser satisfeita antes de uma transição de estado. Um gate tem critérios, evidências, responsável e resultado.

**Handoff**  
Transferência explícita de trabalho entre etapas, pessoas ou agentes, preservando contexto mínimo, estado, decisões, artefatos e pendências.

**Skill**  
Procedimento reutilizável invocável por pessoa ou agente. Uma skill descreve gatilho, entradas, procedimento, critérios, limites e saída; não concede permissões.

**Prompt**  
Instrução versionada que enquadra uma tarefa ou papel de modelo. Não é fonte normativa nem mecanismo de autorização.

**Standard**  
Padrão técnico reutilizável que declara contexto, escopo, alternativas e trade-offs. Sua força depende do estado de aprovação declarado.

**Governance contract**  
Regra normativa com escopo, owner, autoridade de aprovação, invariantes, mecanismo de enforcement, evidências e processo de exceção.

**Runtime**  
Sistema executável que aplica identidade, autorização, validação, limites, aprovações, auditoria e execução. Documentar um controle não significa implementá-lo.

**Work item**  
Unidade rastreável de trabalho com problema, resultado, escopo, critérios de aceitação, owner e estado.

**Spec**  
Descrição aprovada do comportamento e das decisões necessárias para construir uma mudança. Não é uma lista de tarefas de implementação.

**Vertical slice**  
Fatia pequena que entrega um caminho completo e verificável de comportamento, atravessando as camadas necessárias, em vez de entregar uma camada isolada.

**Decision ticket**  
Unidade de investigação que resolve uma decisão ou incerteza, não uma fatia de implementação.

**Evaluation (eval)**  
Conjunto versionado de casos, critérios e resultados usado para avaliar comportamento de agente ou prompt. Uma pontuação agregada isolada não demonstra segurança ou adequação.

## Relações

- SLDC governa código e infraestrutura que implementam o ALDC.
- ALDC governa o agente e seu comportamento operacional.
- Skills executam procedimentos; prompts enquadram tarefas; standards orientam decisões; contracts definem obrigações.
- Runtime aplica controles; evidências demonstram se os controles funcionaram.
- Spec define o que deve ser construído; tickets organizam a execução; gates verificam transições.

## Regras de linguagem

- Não usar "agente" como sinônimo de modelo, prompt ou chamada de LLM.
- Não usar "aprovado" para artefatos em estado `draft` ou `proposed`.
- Não chamar uma instrução textual de controle de acesso.
- Distinguir decisão, tarefa, evidência e execução.
