---
id: NAPSE-IAM-001
version: 0.1.0
status: proposed
owner: pending-designation
approver: pending-designation
scope: "Napse systems that explicitly adopt this contract"
consumers: "APIs, serviços, jobs, agentes, ferramentas e pipelines"
effective_date: null
review_date: null
approval_record: null
---

# Identidade de principal e workload

> **Status de autoridade:** proposta normativa. Os requisitos abaixo só se tornam obrigatórios após aprovação explícita e adoção no escopo declarado.

## Purpose

Estabelecer identidade verificável e separada para usuários, serviços, agentes e workloads que iniciam ou executam ações em sistemas Napse.

## Scope and exclusions

Aplica-se a autenticação de usuários e identidades não humanas, incluindo workloads efêmeros, agentes e delegação entre sistemas. Não prescreve um IdP, protocolo, formato de token ou fornecedor específico.

## Normative requirements

1. Cada principal MUST possuir identificador estável, tipo explícito e autoridade emissora verificável. Tipos mínimos: `user`, `service`, `agent` e `workload`.
2. Sistemas MUST autenticar o principal antes de tomar decisões de autorização. Identificadores enviados pelo cliente, nomes de agente, headers arbitrários ou conteúdo de prompt MUST NOT ser aceitos como prova de identidade.
3. Identidades humanas MUST NOT ser compartilhadas entre pessoas. Workloads e agentes MUST usar identidades próprias, distintas das identidades de operadores e usuários finais.
4. Credenciais de workload SHOULD ser efêmeras, limitadas por audiência e ambiente, rotacionáveis e revogáveis. Segredos de longa duração exigem justificativa e controle compensatório documentados.
5. Uma identidade de agente MUST distinguir o agente lógico, sua versão publicada e a instância de execução quando essa distinção for relevante à autorização e auditoria.
6. Delegação MUST preservar o principal original, o delegante, o sujeito em nome de quem a ação ocorre, o escopo delegado e a validade. A delegação MUST NOT ampliar privilégios além dos concedidos ao delegante.
7. Identidades e credenciais de desenvolvimento, staging e produção MUST ser separadas. Falha de autenticação MUST resultar em negação, nunca em fallback para identidade implícita ou compartilhada.

## Actors and trust boundaries

Atores: usuário, operador, serviço emissor, workload, agente, provedor de identidade e serviço destinatário. Fronteiras de confiança ocorrem na autenticação, emissão/validação de credenciais, delegação, troca entre tenants e passagem entre ambientes.

## Threats and failure modes

Impersonação, falsificação de headers, replay de credenciais, confusão entre agente lógico e instância, delegação excessiva, credencial órfã e uso de identidade de produção em ambiente inferior.

## Enforcement

- Runtime/gateway: validar emissor, assinatura ou prova equivalente, audiência, validade, ambiente e atributos de identidade.
- Serviços: rejeitar identidade não autenticada e manter contexto de principal/delegação até o ponto de efeito.
- Operação: provisionar, rotacionar, expirar e revogar identidades; impedir credenciais de produção em ambientes inferiores.
- Processo: registrar owner e inventário de identidades não humanas.

## Evidence and conformance tests

- Testes de identidade ausente, inválida, expirada, revogada, audiência incorreta e tentativa de impersonação.
- Evidência de separação entre identidade humana, serviço, agente e workload.
- Inventário com owner, emissor, ambiente, finalidade, validade e procedimento de revogação; sem material secreto.
- Eventos de autenticação e delegação correlacionáveis à ação executada.

## Exceptions

Exceção exige owner do sistema, autoridade de segurança, justificativa, ambiente/identidade exatos, controles compensatórios, prazo de expiração e registro auditável. Credencial compartilhada sem owner ou sem revogação não é elegível para exceção.

## Compatibility and migration

Mudança de issuer, subject format, trust anchor, claims ou cadeia de delegação exige análise de compatibilidade. Migração deve permitir coexistência controlada quando necessária e terminar com revogação da identidade antiga; não manter aliases indefinidamente.

## Change log

- 0.1.0 — proposta inicial para revisão; ainda sem owner/approver designados.
