---
name: sldc-security-review
description: Avalia ameaças e controles de uma mudança e do uso de agentes. Use quando houver dados, auth, integrações, dependências, rede, infraestrutura ou operações sensíveis.
---

# SLDC Security Review

## Propósito

Verificar se a mudança e o ambiente de execução limitam acesso, exposição e impacto de falhas.

## Entradas

- Work item e arquitetura;
- diff e dependências;
- classificação de dados;
- perfil do sandbox e permissões do agente;
- resultados dos scanners autorizados.

## Procedimento

1. Identifique ativos, dados, atores, fronteiras e trust boundaries.
2. Avalie entradas não confiáveis, autenticação, autorização e validação.
3. Avalie armazenamento, logs, transporte, retenção e exclusão de dados.
4. Verifique secrets, permissões, dependências e supply chain.
5. Avalie prompt injection e conteúdo externo se agente ou LLM estiver no fluxo.
6. Confirme que o agente não acessa host, home, secrets, rede interna ou produção além do necessário.
7. Confirme que ações destrutivas, migrations e publicação exigem aprovação.
8. Analise resultados de scanner e diferencie falso positivo de vulnerabilidade real com evidência.
9. Classifique achados e recomende controles proporcionais.
10. Não execute exploração, fuzzing agressivo ou operação destrutiva fora de ambiente explicitamente autorizado.

## Critérios de qualidade

- A ameaça está ligada a ativo e impacto.
- Controles são aplicados na arquitetura/runtime, não só em prompt.
- Exceções têm responsável, justificativa e prazo.
- Ausência de finding em scanner não é tratada como prova de segurança.

## Saída

Threat model resumido, achados, controles existentes, lacunas e riscos residuais.

## Limites

A skill não concede permissão para acessar redes, dados ou ambientes. Se um teste exigir autorização, interrompa e solicite escopo explícito.
