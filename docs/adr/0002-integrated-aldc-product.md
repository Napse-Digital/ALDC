# ADR-0002: ALDC como produto open source integrado e extensível

- **Status:** proposed for human review
- **Date:** 2026-12-16
- **Decision owners:** repository maintainers
- **Scope:** produto ALDC, sua distribuição oficial e a evolução deste repositório
- **Supersedes:** [ADR-0001](0001-library-versus-runtime.md)

## Context

O ADR-0001 estabeleceu este repositório como uma biblioteca de definições e determinou que runtime, adapters, policy enforcement e execução de avaliações fossem mantidos em projetos separados. Essa decisão protegia a distinção entre documentação normativa e mecanismos executáveis, mas também fragmentava o produto pretendido.

O escopo agora definido para o ALDC é mais amplo: entregar um sistema open source, plug-and-play e utilizável em repositórios novos ou existentes, capaz de conduzir e controlar o ciclo de vida de software e agentes desde a concepção até deploy e operação. Para cumprir esse objetivo, o ALDC precisa fornecer uma implementação funcional e coerente de suas próprias regras, não apenas publicar definições para que terceiros construam o produto.

A separação entre domínio, execução, políticas e integrações continua necessária. Ela deve ser realizada por módulos e contratos internos claros, não por fragmentação obrigatória em múltiplos produtos ou repositórios.

## Requirements and constraints

- **Functional:** Core, lifecycle engine, interfaces operacionais e adapters oficiais compõem uma distribuição ALDC completa; suportar software e agentes; funcionar em repositórios novos e existentes.
- **Portability:** não assumir um provedor de modelo, harness, runtime externo, cloud ou CI específico.
- **Security:** autorização, validação, aprovação humana, isolamento e enforcement devem ser aplicados por componentes executáveis confiáveis; prompts e skills não concedem permissões.
- **Open source:** interfaces, capacidades, limites, licença, processo de contribuição, testes e proveniência de releases devem ser transparentes.
- **Operations:** instalação, atualização, compatibilidade e rollback devem ser documentados e verificáveis.
- **Cost and autonomy:** funcionamento local-first quando tecnicamente possível; nenhum serviço proprietário, telemetria ou cloud obrigatório para o Core.
- **Governance:** o próprio ALDC deve ser desenvolvido e liberado sob SLDC, e usar os controles ALDC aplicáveis a seus próprios agentes.
- **Scope:** contratos Napse permanecem opcionais e aplicáveis somente a consumidores explicitamente dentro do escopo Napse.

## Alternatives considered

### A — Produto integrado, modular e extensível (chosen)

- Um produto e uma distribuição oficial, com Core, lifecycle engine, policy/governance, execução, auditoria/evidências, CLI/API e adapters oficiais no mesmo projeto e repositório principal.
- Módulos internos com responsabilidades e dependências explícitas; adapters implementam contratos estáveis e declaram capacidades.
- Integrações e extensões podem ser opcionais e instaladas separadamente, mas o funcionamento essencial do ALDC não depende de projetos externos independentes.
- **Benefits:** experiência plug-and-play coerente; testes de conformidade cruzados; governança e releases coordenados; menor fragmentação; capacidade de dogfooding.
- **Costs/risks:** maior escopo do repositório; disciplina modular e compatibilidade interna são necessárias; releases podem exigir coordenação.

### C — Core integrado com implementações essenciais distribuídas em projetos independentes

- Core, CLI e interfaces no ALDC, mas runtimes, enforcement e integrações especializadas em projetos independentes.
- **Benefits:** ciclos de release e ownership independentes quando há fronteiras organizacionais ou operacionais reais.
- **Costs/risks:** instalação e compatibilidade mais complexas; dependências e versões distribuídas; experiência plug-and-play enfraquecida; risco de o produto depender de componentes externos para cumprir seu escopo central.

### Biblioteca normativa + consumidores externos (previous ADR-0001)

- Mantém somente definições no repositório e deixa a implementação executável para consumidores.
- **Reason rejected for the product scope:** adequada a uma biblioteca de padrões, mas insuficiente para o produto ALDC completo que se pretende entregar.

## Decision

Adotar a **opção A: produto ALDC integrado, modular e extensível**, distribuído oficialmente a partir de um único projeto/repositório principal.

A decisão não determina um monólito desorganizado, nem exige que todo componente execute no mesmo processo. Ela define unidade de produto, governança, distribuição e responsabilidade. A topologia de execução (monólito, processos auxiliares ou serviços opcionais) será decidida separadamente com base em requisitos demonstráveis.

O produto deve conter, em módulos internos com contratos explícitos:

1. **Domain/Core:** identidade, entidades, versões, estados, invariantes e modelo de evidências.
2. **Lifecycle Engine:** orquestração e transições dos ciclos SLDC e ALDC, validações e handoffs.
3. **Policy & Governance:** avaliação de políticas, autoridade, aprovações, waivers e gates.
4. **Execution:** execução controlada de operações e integração com ambientes autorizados.
5. **Audit & Evidence:** trilha de auditoria, proveniência, verificações e resultados.
6. **Adapter Layer:** contratos universais, catálogo de capacidades, implementações oficiais e testes de conformidade.
7. **Interfaces & Distribution:** CLI, API, bootstrap, configuração, instalação, atualização e documentação.

Esses módulos são uma decomposição lógica inicial, não uma imposição antecipada de pacotes, linguagens ou processos.

### Adapter rules

- O Core define invariantes e políticas de domínio; adapters não podem redefini-las nem contorná-las.
- Um contrato universal define ciclo de vida, capacidades, erros, idempotência quando aplicável, autorização, evidências e requisitos de conformidade.
- Cada adapter traduz esse contrato para a semântica do sistema externo e declara capacidades suportadas, limitações e requisitos.
- Regras específicas de integração ficam no adapter somente quando traduzem comportamento próprio do sistema externo. Políticas que alteram autoridade, risco ou significado de uma decisão pertencem ao modelo/policy layer do ALDC.
- Adapters oficiais fazem parte do produto e passam pelos mesmos gates SLDC, testes, revisão de segurança e política de release.
- Adapters de terceiros podem existir como extensões opcionais, por interfaces públicas e versionadas; não são pré-requisito para o Core funcionar.
- Ausência, falha ou capacidade não suportada deve ser explícita; nunca simular sucesso ou descartar silenciosamente controles exigidos.

### Explicit non-goals

- Não obrigar todos os módulos a rodar em um único processo.
- Não exigir que todas as integrações sejam instaladas por padrão.
- Não incorporar credenciais, serviços proprietários, cloud ou telemetria obrigatórios.
- Não fixar Codex, Deep Agents, um provider de modelo ou um runtime específico como arquitetura central.
- Não transformar regras Napse em requisitos universais do ALDC.
- Não prometer deploy universal sem adapter, credenciais, ambiente e evidência compatíveis.

## Consequences

- **Positive:** produto completo com fronteiras internas; experiência plug-and-play; autoridade e evidências consistentes; testes end-to-end e de conformidade no mesmo ciclo de release.
- **Negative:** maior responsabilidade de manutenção do projeto principal; necessidade de política de compatibilidade para interfaces e adapters.
- **Accepted risks:** crescimento do escopo e coordenação de releases; mitigados por modularidade, dependências opcionais e critérios de extração baseados em evidência.
- **Migration:** revisar roadmap, README, arquitetura do repositório e documentação de adapters; tratar ADR-0001 como superseded. Nenhum runtime ou enforcement é declarado implementado por esta decisão.
- **Observation:** revisar a decisão se fronteiras organizacionais, de segurança, escala ou operação demonstrarem necessidade real de extrair um componente; extração não altera a unidade do produto nem torna dependências externas obrigatórias.

## Review evidence

Validar a arquitetura contra cenários de repositório novo e existente, evolução de API, agente com ferramentas, mudança de agente, migração de harness/provider, suspensão/revogação, rollback de software e experimento sem produção. A decisão só estará operacionalmente demonstrada quando o Core funcionar sem integrações externas obrigatórias e os adapters oficiais passarem por testes de contrato e conformidade.
