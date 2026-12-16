---
name: sldc-security-review
description: Avalia ameaças, fronteiras de confiança e controles de segurança proporcionais à mudança, da arquitetura ao runtime. Use em mudanças R2/R3 ou quando houver dados sensíveis, auth, integrações, dependências, rede, infraestrutura ou agentes.
metadata:
  invocation: implicit
  version: 1.0.0
---

# SLDC Security Review

## Propósito

Avaliar se a mudança e seu ciclo de entrega limitam acesso, exposição e impacto de falhas. A skill produz evidência e recomendações; não concede autorização nem substitui revisão humana.

## Entradas

- Work item, critérios de aceitação e perfil de risco;
- arquitetura, fluxo de dados e trust boundaries;
- diff, contratos, schemas e dependências;
- classificação de dados e requisitos de retenção;
- perfil do sandbox, permissões e integrações do agente;
- pipeline, artefatos e ambientes envolvidos;
- resultados dos scanners autorizados.

## Procedimento

1. **Classifique o risco:** use R0–R3 em `docs/security-lifecycle.md`. Se houver dúvida entre dois níveis, registre a incerteza e adote temporariamente o nível mais alto.
2. **Mapeie ativos e fronteiras:** atores, dados, entradas, saídas, serviços, ferramentas, credenciais e mudanças de privilégio.
3. **Modele ameaças proporcionalmente:** para R2/R3, considere STRIDE onde fizer sentido; registre ameaça, ativo, caminho, impacto, controle e evidência. Não produza listas genéricas desconectadas da arquitetura.
4. **Revise contratos e entradas:** validação na borda, schema, limites de tamanho, normalização, validação semântica, erros controlados e proteção contra mass assignment/deserialização insegura quando aplicável.
5. **Revise identidade e autorização:** autenticação, autorização por recurso/ação, menor privilégio, escopos de tokens, separação de ambientes, revogação e trilha de auditoria.
6. **Revise dados:** classificação, transporte, armazenamento, logs, retenção, exclusão e redaction de PII/secrets.
7. **Revise agentes e execução:** prompt injection, ferramentas concedidas, sandbox, mounts, rede, egress, capabilities, limites de recursos e ausência de acesso à produção.
8. **Revise supply chain:** origem e licença de dependências, vulnerabilidades, workflows, permissões de CI, SBOM/proveniência/assinatura quando aplicáveis.
9. **Avalie testes e scanners:** selecione SAST, SCA, secret scanning, IaC/container scanning, fuzzing e DAST pelo perfil e artefato. Triagem exige evidência; scanner não prova ausência de vulnerabilidade.
10. **Avalie runtime e recuperação:** rate limiting/WAF quando pertinente, logs seguros, alertas, monitoramento, backups, rollback e resposta a incidente.
11. **Classifique achados:** severidade, explorabilidade, impacto, alcance, evidência, correção, responsável e prazo.
12. **Declare o gate:** PASS, BLOCKED, WAIVED ou N/A, com evidência e justificativa.

## Critérios de qualidade

- A ameaça está ligada a ativo, fronteira, caminho e impacto.
- Controles são aplicados na arquitetura/runtime, não apenas em prompt ou documentação.
- Validação de schema não é confundida com autorização.
- Menor privilégio é verificável e revogável.
- Exceções têm responsável, justificativa, escopo e prazo.
- Testes e scanners têm escopo autorizado e limites de execução.
- Ausência de finding não é tratada como prova de segurança.

## Saída

1. Perfil de risco e justificativa.
2. Ativos, atores e fronteiras relevantes.
3. Threat model resumido para R2/R3.
4. Controles existentes e evidências.
5. Achados priorizados e recomendações.
6. Exceções, bloqueios e riscos residuais.
7. Status do gate.

## Limites

Não execute exploração, fuzzing agressivo, DAST, varredura de rede ou operação destrutiva sem autorização e escopo explícitos. Não acesse produção nem use credenciais de produção. Se o teste exigir permissão, interrompa e solicite autorização específica.
