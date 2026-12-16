# Catálogo de ferramentas do SLDC

A empresa escolhe ferramentas por capacidade e evidência. A tabela define o que precisa existir; exemplos são opções, não dependências obrigatórias deste repositório.

## Matriz de capacidades

| Capacidade | Necessidade | Baseline recomendada | Exemplos | Condição de aceitação |
|---|---|---|---|---|
| Código-fonte e histórico | Obrigatória | Git + repositório remoto privado | GitHub | Branches, histórico, tags e revisão rastreáveis |
| Gestão de demanda | Obrigatória | Issue/work item com template | GitHub Issues | Objetivo, dono, aceitação, risco e estado claros |
| Ambiente reproduzível | Obrigatória | Container ou ambiente declarativo | Podman, devcontainer, Nix, asdf/ mise | Outra máquina reproduz o setup documentado |
| Execução de agente | Obrigatória quando IA programa | CLI/IDE com leitura do repo, terminal, diff e permissões | Codex CLI, Claude Code, OpenCode | Ações observáveis e permissões delimitáveis |
| Isolamento do agente | Obrigatória para agente com terminal | Workspace isolado e execução sem privilégios | Podman rootless, bubblewrap; VM descartável para maior risco | O agente não acessa host, credenciais ou produção |
| Testes | Obrigatória | Runner nativo da stack | pytest, Vitest, Jest, RSpec, Go test, cargo test | Comando único e repetível documentado |
| Formatação e lint | Obrigatória | Formatter e linter da linguagem | Ruff, ESLint, Prettier, RuboCop, rustfmt, Clippy | Executa localmente e no CI |
| Tipos/compilação | Conforme stack | Type checker ou compilador | tsc, mypy, pyright, cargo check | Falhas bloqueiam integração quando aplicável |
| CI | Obrigatória | Pipeline em pull request | GitHub Actions | Executa gates sem depender da máquina de quem programou |
| Segurança de código | Obrigatória | Segredos, dependências e análise estática | Gitleaks, Dependabot, OSV-Scanner, Semgrep, CodeQL | Resultado registrado; exceções têm dono |
| Segurança de artefato | Condicional | Scanner e SBOM para imagens/pacotes | Trivy, Syft/Grype | Aplicado quando há imagens ou distribuição de artefatos |
| Revisão | Obrigatória | Diff + checklist humano | GitHub Pull Requests | Revisor humano identificado |
| Release | Obrigatória para software publicado | Pipeline reproduzível e tags | GitHub Actions, registry, pacote assinado | Versão, artefato e commit correlacionados |
| Operação | Conforme criticidade | Logs, métricas, alertas e runbooks | OpenTelemetry + backend escolhido | Incidentes são detectáveis e investigáveis |

## Kit mínimo de operação

Para começar sem excesso de camadas:

1. **Git + GitHub:** histórico, issues, pull requests e Actions.
2. **Um agente de programação principal:** CLI ou IDE com contexto do repositório e capacidade de executar validações.
3. **Um ambiente isolado:** Podman rootless para tarefas comuns; VM descartável para tarefas de maior risco ou código não confiável.
4. **Ferramentas nativas da stack:** formatter, linter, type checker, runner de testes e build.
5. **CI obrigatório:** repete as validações locais em pull requests.
6. **Segurança básica automatizada:** scanner de segredos, dependências e análise estática.
7. **Revisão humana e staging:** nada vai diretamente do agente para produção.

A primeira implementação não precisa de orquestrador multiagente, servidor de memória vetorial, RAG, fila de agentes ou plataforma de observabilidade complexa.

## Ferramentas opcionais e gatilhos

| Ferramenta/capacidade | Adotar quando |
|---|---|
| Playwright ou Cypress | Fluxos de interface precisam de testes reais em navegador |
| Testes de contrato | Serviços independentes compartilham APIs ou eventos |
| Testes de carga | Há SLO de throughput/latência ou gargalo medido |
| OpenTelemetry | Logs e métricas existentes não permitem diagnosticar fluxos distribuídos |
| SBOM + assinatura | Artefatos são distribuídos, regulados ou exigem cadeia de suprimentos verificável |
| Renovate | Volume de dependências/PRs de atualização supera a capacidade manual |
| Memória persistente externa | Markdown versionado deixou de resolver handoff ou localização de conhecimento |
| MCP ou integrações próprias | Uma ferramenta real precisa de acesso estruturado e repetível que CLI/API atual não resolve |
| Multiagente | Trabalho pode ser dividido em partes independentes e o ganho superar coordenação, custo e risco |
| Orquestrador/graph | Há estado, retomada, ramificação ou coordenação complexa comprovada; não apenas uma sequência curta de prompts |
| Modelo local | Privacidade, latência, disponibilidade ou custo justificam a manutenção do hardware e do serving |

## Regras de seleção

- Avalie adequação ao domínio, segurança, manutenção, licença, custo total e facilidade de recuperação.
- Prefira ferramenta conhecida e removível a camada nova que se torna dependência central.
- Separe preço por token, tempo de execução, qualidade, taxa de retrabalho e custo humano.
- Não escolha modelo por benchmark isolado. Use tarefas representativas e critérios de aceitação do próprio produto.
- Faça uma prova de conceito limitada antes de alterar a stack de produção.
- Não use uma ferramenta por estar em alta; registre qual dor ela resolve.

## Perfil técnico por repositório

Cada projeto consumidor deve manter um arquivo próprio (por exemplo, `docs/project-profile.md`) contendo:

- linguagem, frameworks e versões suportadas;
- sistema operacional e dependências de build;
- layout de diretórios e fronteiras de módulos;
- comandos canônicos de setup, lint, typecheck, teste, build e release;
- serviços externos, contratos e dependências;
- dados, classificação e requisitos de privacidade;
- ambientes, deploy, observabilidade e rollback;
- permissões que o agente recebe.

Este kit não inventa comandos de build para projetos cuja stack ainda não foi definida.


## Segurança ao longo do ciclo

A lista abaixo complementa a matriz de capacidades. Selecione ferramentas conforme stack, exposição e perfil R0–R3 definido em `docs/security-lifecycle.md`.

| Capacidade | Aplicação | Exemplos | Evidência esperada |
|---|---|---|---|
| Secret scanning local | Recomendado para todo repositório com commits | Gitleaks, detect-secrets, hooks pre-commit | Commit bloqueado quando segredo novo é detectado; CI repete a verificação |
| SAST | Código executável; aprofundar em R2/R3 | Semgrep, CodeQL, Bandit, analisadores nativos | Findings triados e associados ao commit |
| SCA e licença | Dependências de build/runtime | Dependabot, OSV-Scanner, Trivy, Snyk | CVEs, alcance, correção e licença avaliados |
| Contract/schema testing | APIs, eventos, jobs e ferramentas | OpenAPI, JSON Schema, Zod, Pydantic | Payload inválido rejeitado sem vazamento de detalhes internos |
| Fuzz/property testing | Parser, protocolo, serialização ou entrada complexa | Hypothesis, fast-check, Jazzer, libFuzzer | Corpus, limites e falhas reproduzíveis |
| IaC/container scanning | Quando houver imagens, manifests ou IaC | Trivy, Checkov, Hadolint | Configuração e findings revisados |
| DAST | Aplicações HTTP em staging autorizado | OWASP ZAP; Nuclei com templates revisados | Escopo, relatório e triagem |
| SBOM/proveniência/assinatura | Distribuição de artefatos ou risco de supply chain relevante | Syft, CycloneDX, SPDX, Sigstore/Cosign | Componentes e origem do artefato verificáveis |
| Secret manager | Serviços implantados com secrets | Vault, Infisical, cloud secret manager | Secrets separados por ambiente, acesso mínimo e rotação |
| Runtime detection | Workloads/containers críticos ou execução dinâmica | Falco, mecanismos nativos da plataforma | Eventos relevantes, alertas e runbook testados |
| WAF/rate limiting | Serviço exposto sujeito a abuso | WAF da plataforma, gateway, middleware | Limites testados e alertas observáveis |

Assinatura GPG/SSH de commits é uma política de identidade e integridade que pode ser exigida por equipe, compliance ou cadeia de contribuição. Não substitui revisão, proteção de branch ou assinatura de artefato.

Não adote Distroless, Alpine, gVisor, Firecracker, WAF ou RASP por checklist. Escolha imagens e isolamento considerando compatibilidade, depuração, threat model e capacidade operacional. A ausência de uma ferramenta não é automaticamente uma lacuna se o controle equivalente estiver demonstrado.
