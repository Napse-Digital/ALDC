# ALDC — estado do projeto (cache)

**Snapshot verificado:** 2026-12-28  
**Repositório:** Napse-Digital/ALDC  
**Main baseline:** 758cac38b2454c429c653134358ba1a85d707f34

## Papel

ALDC é o sistema integrado de engenharia e lifecycle para software e agentes. Change é a unidade de governança; SLDC e agent lifecycle são domínios especializados sobre um core comum.

## Estado implementado

- Core de domínio P1 está em main: registros imutáveis e comandos puros para Project, Change, ScopeRevision, WorkUnit, EngineeringExecution, artefatos, evidências, verificações e autoridade. Continua in-memory.
- Adapter outbound ALDC→NAF foi mesclado e chama o contrato HTTP documentado: identidade técnica, validação de especificação, runtime binding e solicitações de avaliação.
- CHG-0003 de transição de versão de agentes foi mesclada em PR #18; implementação valida referências Git imutáveis, quiescence receipts, aprovação/ativação e retomada com versão exata.
- O teste real ALDC adapter → NAF FastAPI/ASGI já passou in-process no workflow 50335348975 para a integração anterior; esse resultado não prova deployment.
- A atualização manual de integração combinada para os contratos mais recentes de CHG-0003/CHG-0011 ainda requer execução específica.

## Limites atuais

- O core permanece em memória; não há persistência canônica durável, serviço/API ALDC operacional, identidade confiável provisionada ou enforcement externo completo.
- O adapter NAF é um cliente contra o contrato OpenAPI; não existe serviço NAF implantado/staging conectado.
- O runtime precisa demonstrar interrupção real, snapshots persistidos, reconciliação de efeitos e restauração de versão antes de qualquer alegação de produção.

## Continuidade

Consultar a roadmap em docs/engineering/roadmap.md e as Changes bootstrap em docs/engineering/changes/. Confirmar os PRs e CI atuais antes de retomar. Este arquivo é apenas um snapshot, não autoridade de lifecycle.
