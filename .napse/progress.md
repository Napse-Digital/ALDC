# Handoff — ALDC

**Snapshot:** 2026-12-28  
**Main baseline verificado:** 758cac38b2454c429c653134358ba1a85d707f34  
**Continuidade:** PR #20 — README status reconciliation + .napse cache normalization.

P1 core está merged e in-memory. O adapter ALDC→NAF e a transição de versão de agentes estão implementados. O ponto operacional pendente é validar a integração cruzada dos contratos mais recentes contra a versão NAF atual; o teste anterior 50335348975 não cobre automaticamente CHG-0011.

Antes de continuar, conferir branch/PRs e CI em ALDC e NAF, depois retomar a próxima WorkUnit não bloqueada na roadmap.
