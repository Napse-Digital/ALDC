# Piloto retrospectivo do modelo conceitual SLDC em projetos Napse

- **Data da análise:** 2026-12-16
- **Modelo avaliado:** docs/domain/change-data-model.md
- **Status:** retrospective pilot / proposed
- **Método:** inspeção de PRs, diffs, metadados e checks do GitHub; sem executar código dos projetos e sem alterar seus repositórios.
- **Objetivo:** avaliar se o modelo representa mudanças reais com evidência, incerteza, autoridade, gates e rastreabilidade suficientes.

> Este piloto é retrospectivo. Os PRs são artefatos reais de engenharia, mas não foram originalmente registrados como entidades Change, e o modelo ainda não está implantado como mecanismo operacional. As classificações abaixo são uma reconstrução analítica limitada às informações disponíveis no GitHub.

## 1. Amostra e fontes

| Caso | Repositório / PR | Estado observado | Evidência disponível |
|---|---|---|---|
| A — documentação e ativos | [napse-foundations#10](https://github.com/Napse-Digital/napse-foundations/pull/10) | Merged em 2026-12-06; 2 arquivos, 2 commits | PR e diff; nenhuma execução de CI associada ao head. |
| B — intake multi-repositório | [Naf-Sdk#17](https://github.com/Napse-Digital/Naf-Sdk/pull/17) | Open / draft; 10 arquivos, 13 commits | PR, diff, contrato de intake e check CI com sucesso. |
| C — segurança e observabilidade | [MedCortex#5](https://github.com/Napse-Digital/MedCortex/pull/5) | Open / draft; target homolog; 48 arquivos, 7 commits | PR, diff e dois checks CI com falha no mesmo estágio. |

### Limites da amostra

A amostra cobre uma alteração documental integrada, uma implementação de intake com autorização futura e uma mudança de segurança/observabilidade bloqueada por CI. Não cobre todos os domínios da Napse, nem permite estimar estatisticamente a frequência de cada classe de mudança.

## 2. Caso A — mudança documental de baixo alcance executável

**Fonte:** [Napse-Digital/napse-foundations#10](https://github.com/Napse-Digital/napse-foundations/pull/10)

O PR documentou assets do Creative Engine que já existiam na branch base e corrigiu o quick start. Não adicionou nem substituiu os SVGs descritos. O PR foi integrado à main; não foram encontrados check runs associados ao head.

A árvore do commit base do PR (`0fc75dbe0e9dc5db0157553f84a47687c7e8927a`, tree `acc9714b97660c3439d07b35a91233943c825a54`) contém os três SVGs com os mesmos blob SHAs citados no PR: `napse-organic-field.svg` (`38d69c…`), `napse-palette-board.svg` (`89573c…`) e `napse-social-template.svg` (`3f902a…`). O corpo do PR declara que foram analisados como XML válido e que suas dimensões foram verificadas. Essa declaração é rastreável, mas não é equivalente a um relatório de execução CI anexado e independente.

**Representação no modelo:**

- Change: regime delivery, pois houve integração em branch compartilhada.
- ScopeRevision: README e documentação dos assets; os SVGs preexistentes devem ser identificados como contexto/artefatos referenciados, não como arquivos alterados.
- ArtifactReference: PR, commits e links aos SVGs existentes.
- Claim: “os SVGs referenciados já existiam na base” e “os assets são SVG/XML válidos”.
- Evidence: árvore da base e referências aos arquivos; declaração de validação no corpo do PR.
- Verification: a existência dos arquivos pode ser verificada diretamente; a declaração de parsing não deve ser promovida a verified sem preservar o resultado ou reproduzir a verificação.
- GateEvaluation: controles de código executável podem ser N/A se uma regra objetiva determinar que o escopo não alterou código, configuração executável ou runtime. Revisão documental, links e integridade continuam aplicáveis.

**Resultado do teste:** o modelo consegue distinguir N/A legítimo de ausência de check. O fato de não existir CI não prova que o controle é inaplicável. A evidência declarada no PR deve conservar sua proveniência e limitações.

## 3. Caso B — intake com plano multi-repositório e autorização vinculada

**Fonte:** [Napse-Digital/Naf-Sdk#17](https://github.com/Napse-Digital/Naf-Sdk/pull/17)  
**CI:** [run 47718838652](https://github.com/Napse-Digital/Naf-Sdk/actions/runs/47718838652) — conclusão success no head 3437491966c9b451ffd2fdfef586a2b4fac9f983.

O PR adiciona contratos tipados para intake, validação de dependências como DAG, preview sem efeitos externos e um endpoint de commit dependente de adapter injetado. A proposta vincula aprovação a preview, hash do plano, repositórios, ação, versão de política e expiração. O adapter de commit real não está habilitado por padrão; sem ele, o endpoint falha de forma explícita em vez de simular uma escrita.

O PR continua em draft, mesmo com CI aprovado. Isso é uma demonstração concreta de que validação técnica não equivale a aceitação, autorização de integração ou execução.

**Distinção de escopo:** o PR implementa essa capacidade no repositório Naf-Sdk. O produto, porém, pretende orquestrar tarefas para vários repositórios. Portanto, o PR é uma mudança de um target cujo comportamento de domínio precisa representar planos com vários targets; ele não demonstra que a integração multi-repositório já foi executada.

**Representação no modelo:**

- Change: delivery de desenvolvimento do intake, com target Naf-Sdk.
- ChangeWorkUnit: decomposição de um plano de intake em tarefas por repositório, com dependências em DAG.
- PolicyInputSnapshot: preview normalizado, targets, fatos, perfil derivado e versão de política sdlc-intake-v1.
- PolicyEvaluation: avaliação do plano antes de qualquer efeito externo.
- AuthorityDecision: aprovação humana/competente da ação exata, se concedida.
- AuthorizationGrant: permissão delimitada por principal, plano/hash, ação, targets, versão de política e expiração.
- ExecutionRecord ou Evidence equivalente: resultado efetivo da execução do adapter, incluindo efeitos parciais e idempotência.
- Verification: CI passou no head identificado; isso verifica os controles executados, não a existência de um adapter ou a criação real de Issues/Project items.

**Resultado do teste:** o modelo inicial não explicitava suficientemente a diferença entre atribuir autoridade, decidir e emitir uma permissão consumível. Também não explicava bem a decomposição de uma Change em unidades de execução com dependências. Foram adicionados AuthorizationGrant, ChangeWorkUnit e ChangeRelation, além do vínculo de decisões a plano, ação, target e bundle de política.

**Separação de risco:** os níveis low, medium, high e critical do intake não devem ser convertidos automaticamente em R0–R3. R0–R3 permanecem exclusivamente o eixo de risco de segurança definido no ADR. Delivery profile, urgência e consequências operacionais têm semântica própria.

## 4. Caso C — endurecimento de diagnóstico, dados e logs

**Fonte:** [Napse-Digital/MedCortex#5](https://github.com/Napse-Digital/MedCortex/pull/5)  
**Head observado:** 57a1a7232dd5d6ce6f68988a2615e48b30f7a352  
**Checks:** [run 47709284698](https://github.com/Napse-Digital/MedCortex/actions/runs/47709284698) e [run 47709279199](https://github.com/Napse-Digital/MedCortex/actions/runs/47709279199) — ambos failure.

O PR altera a superfície de diagnóstico, exige token dedicado para o endpoint operacional, remove detalhes sensíveis de respostas/logs e atualiza workflows, configuração de deploy e runbooks. O diff tem 48 arquivos e sete commits; o PR segue em draft e tem como base homolog.

Nos dois runs CI, os passos de typecheck concluíram com sucesso. O passo Test CortexOS ports and provider adapters falhou; os passos posteriores foram ignorados. A causa específica da falha não foi investigada nesta análise, portanto não é atribuída à mudança nem descartada como ruído.

O corpo do PR também relata validações locais, testes de API e smoke HTTP. Esses registros são diferentes dos resultados CI remotos: possuem outra origem, ambiente e contexto. Não devem ser fundidos em uma única afirmação “todos os testes passaram”.

**Representação no modelo:**

- Change: delivery em `implementing`; há verificações individuais satisfatórias, mas a falha no conjunto obrigatório de CI mantém a avaliação global bloqueada. Ainda não accepted/integrated.
- ScopeRevision: API de diagnóstico, logging, secrets, CI/CD, Nginx e runbooks.
- ChangeAssessment: eixos de segurança, privacidade, integridade e consequência operacional precisam ser avaliados separadamente. A classificação R0–R3 não é inferida apenas pelo nome do PR.
- Claim: “o endpoint de diagnóstico exige autenticação”; “logs não expõem PII/secrets”; “a pipeline de qualidade está aprovada”.
- Evidence: diff, testes locais declarados, CI remoto e configurações/artefatos.
- Verification: typecheck pode ter verificação satisfatória própria; o conjunto de testes de ports/adapters falhou no CI observado.
- ObligationEvaluation: controle de CI/testes obrigatórios BLOCKED até a falha ser resolvida ou tratada por regra válida.
- GateEvaluation: gate agregado continua BLOCKED, mesmo que alguns controles individuais estejam PASS.
- AuthorityDecision: não inferir aceite ou autorização de integração a partir de um PR aberto em draft.

**Resultado do teste:** confirma a necessidade de separar ObligationEvaluation de GateEvaluation. O modelo não deve transformar sucesso parcial em PASS agregado, nem esconder uma falha remota por causa de validações locais declaradas.

## 5. Matriz D9 — o que foi efetivamente exercitado

| Critério | Evidência nos casos | Resultado |
|---|---|---|
| Controles proporcionais | Caso A documental versus Caso C segurança/logging | Parcialmente exercitado. |
| Incerteza explícita | Declaração local versus CI remoto no Caso C | Exercitado. |
| N/A objetivo | Caso A sem CI | Exercitado como regra; aplicabilidade depende da política. |
| Eixos independentes de risco | Caso C segurança/privacidade/operação | Parcialmente exercitado; classificação formal não foi refeita. |
| Preservação de Change/evidências/decisões | PRs e commits preservam parte da trilha | Parcial; encerramento exploratório sem integração não foi testado. |
| Autoridade e invariantes | Caso B preview/commit sem adapter e aprovação exata | Parcial; o grant e a execução real ainda não existem. |
| Invalidação após mudança do diff | Nenhum dos três casos demonstra decisão válida seguida de mudança material do objeto | Não exercitado. |
| Waiver formal | Nenhum caso apresenta waiver | Não exercitado. |
| Revisão solo versus independente | Nenhum caso fornece evidência suficiente | Não exercitado. |

## 6. Ajustes derivados do piloto

O uso de casos reais revelou três extensões de domínio:

1. **ChangeWorkUnit e ChangeRelation.** Uma Change pode abranger vários targets; tarefas por repositório podem ser unidades de execução sem virar Changes independentes. Quando autoridade, aceitação ou ciclo de integração forem independentes, devem existir Changes distintas e relações explícitas.
2. **AuthorizationGrant.** A decisão de autoridade precisa emitir uma permissão vinculada a principal, ação, target, plano/snapshot e validade exatos. O grant tem o ciclo active, expired, revoked, consumed. Isso evita que uma aprovação de preview vire autorização genérica para escritas futuras.
3. **GovernanceProfile e bundle de políticas por target.** Repositórios/ambientes diferentes podem ter proteções e capacidades distintas. Uma PolicyEvaluation deve registrar os profiles e as PolicyVersions resolvidas, com precedência e identidade reproduzível.

Esses ajustes foram incorporados ao modelo conceitual na branch associada à PR da biblioteca.

## 7. Conclusão e confiança

A amostra não demonstra validade universal do modelo. Ela demonstra que a fusão corrigida consegue representar três tipos de mudança relevantes para a Napse sem confundir:

- trabalho e artefatos Git;
- fatos e afirmações;
- evidência local e remota;
- verificação individual e gate agregado;
- autorização e execução;
- ausência de check e N/A;
- decomposição de tarefa e fronteira independente de governança.

Minha confiança arquitetural é **moderada-alta, não conclusiva**. A probabilidade subjetiva de o modelo revisado ser uma base adequada para os tipos de mudança representados por esta amostra fica em torno de **80–90%**. Não é taxa empírica nem estimativa estatística da totalidade dos projetos Napse; três casos retrospectivos são uma amostra pequena e enviesada para mudanças já registradas em PR.

A evidência ainda não sustenta a aprovação definitiva do modelo. A lacuna de maior importância é testar prospectivamente a invalidação: registrar uma verificação e uma decisão sobre um snapshot, alterar materialmente o diff e confirmar que somente as dependências afetadas perdem validade e que o gate retorna a BLOCKED.

## 8. Fronteira deste piloto

Foi feita leitura de artefatos reais do GitHub e validação documental da proposta. Não foram executados testes nos repositórios Naf-Sdk, MedCortex ou napse-foundations, nem criadas Changes nesses projetos. Nenhum PR externo foi alterado, integrado ou autorizado por este piloto.

A aprovação do modelo e a adoção operacional permanecem decisões distintas. O documento principal continua proposed até que os cenários de fronteira, especialmente invalidação, autoridade e waiver, sejam exercitados.
