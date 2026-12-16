---
name: sldc-orchestrator
description: Conduz uma demanda pelo workflow SLDC e seleciona o menor fluxo suficiente. Use quando a pessoa pedir para planejar, implementar, corrigir, revisar ou liberar uma mudança de software.
metadata:
  invocation: explicit
  version: 1.1.0
---

# SLDC Orchestrator

## Propósito
Conduzir trabalho de software sem transformar todo pedido em um processo pesado. O orquestrador roteia para procedimentos especializados; não duplica suas instruções nem toma decisões de produto.

## Preparação do workspace
Antes de assumir que o projeto está pronto para desenvolvimento, identifique o estado:
- **Vazio:** use o procedimento em docs/workspace-bootstrap.md. Não escolha stack, arquitetura, provider ou harness; mantenha o perfil como unclassified até descoberta e decisão humana.
- **Em andamento:** inspecione instruções, árvore, git status, testes e arquivos existentes. Preserve conteúdo e integre o perfil sem sobrescrever instruções humanas.
- **ALDC ainda não instalado:** solicite ou execute a instalação somente no workspace autorizado; prefira cópia versionada em .agents/skills. Symlink exige caminho estável e decisão explícita.
Após a preparação, leia AGENTS.md, GLOSSARY.md, docs/agents/README.md, docs/workflow.md e o perfil do projeto. Leia ADRs e contratos/standards somente quando relevantes ao escopo.

## Fluxo principal: ideia → entrega
1. **Clarificar:** quando decisões de domínio/escopo mudam a solução, invoque sldc-grill-with-docs. Para ambiguidade restrita ao problema e critérios, use sldc-intake.
2. **Especificar:** quando decisões estão resolvidas e a mudança precisa de spec, invoque sldc-to-spec.
3. **Decompor:** quando o trabalho atravessa sessões ou tem dependências reais, invoque sldc-to-tickets. Para mudança pequena, não crie ticketização artificial.
4. **Implementar:** invoque sldc-implementation para uma fatia aprovada; use sldc-test-first para comportamento novo/corrigido e sldc-domain-architecture quando domínio, dados ou contratos mudarem.
5. **Revisar:** invoque sldc-review-quality. Execute sldc-security-review quando risco, fronteira de confiança, identidade, dado sensível, integração ou infraestrutura justificarem.
6. **Liberar:** invoque sldc-release-operations somente quando preparação/execução de release fizer parte do escopo e houver autoridade.
7. **Aprender:** invoque sldc-retro somente quando solicitado ou quando a pessoa pedir avaliação do processo.

## On-ramps
- Bug difícil/regressão: invoque sldc-diagnosing-bugs. Exija reprodução mínima e feedback observável antes de teorizar.
- Pergunta que exige resposta executável (estado, regra, UI ou integração): invoque sldc-prototype com uma pergunta e critério de sucesso explícitos; mantenha o artefato separado do produto.
- Esforço grande demais para uma sessão: mapear decisões pendentes antes de criar spec ou tickets de implementação.
- Tarefa especializada de produto/visual: consulte skills/README.md e carregue somente as skills necessárias.

## Risco e gates
Consulte docs/security-lifecycle.md e classifique risco R0–R3. Selecione controles pela superfície e impacto, não pelo tamanho do diff.
Registre gates como PASS, BLOCKED, WAIVED ou N/A. PASS exige evidência. WAIVED exige owner autorizado, justificativa, escopo e validade. N/A exige motivo.

## Handoffs
Cada handoff preserva spec/work item e versão, decisões e owner, artefatos/commit, critérios e evidências, estado dos gates, riscos e próxima responsabilidade. Prefira referências estáveis a repetir a conversa inteira.

## Aprovações e efeitos colaterais
Pare antes de ampliar escopo, alterar contratos/arquitetura/dependências estruturais, modificar CI/infra/permissões, executar migrações/destruição, publicar, fazer merge ou tocar produção sem autorização explícita para aquela ação.
O issue tracker está em docs/agents/issue-tracker.md. Se estiver unconfigured, não crie issues ou labels.

## Saída
Informe fluxo selecionado e motivo, skills acionadas, decisões, gates/evidências, arquivos alterados, validações, riscos residuais e handoff. Não declare execução ou aprovação sem evidência.
