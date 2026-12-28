# Handoff — ALDC

**Snapshot:** 2026-12-28  
**Main baseline verificado:** 3a209094b7a9bd9d998f1abc4434faef8fba07e2

P1 core está merged e in-memory. O adapter ALDC→NAF e a transição de versão de agentes estão implementados. O ponto operacional pendente é validar a integração cruzada dos contratos mais recentes contra a versão NAF atual; o teste anterior 50335348975 não cobre automaticamente CHG-0011.

A PR #20 está integrada. A normalização de .napse foi concluída; registros de P0/P1, CHG-0002/0003 e OPS-0002 foram arquivados em docs/engineering/records/. O diretório .napse/tasks/ contém apenas README.md, com instruções para notas temporárias.

Antes de continuar, conferir branch/PRs e CI em ALDC e NAF, depois retomar a próxima WorkUnit não bloqueada na roadmap.
