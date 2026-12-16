# Segurança ao longo do ciclo de vida

Este documento transforma requisitos de segurança em controles aplicáveis ao SLDC. Ele complementa `docs/architecture.md`, `docs/agent-security.md`, `docs/quality-engineering.md` e `docs/delivery-operations.md`; não substitui esses documentos.

## Princípio de aplicação

Segurança é uma propriedade do sistema e do processo de entrega, não uma etapa isolada nem uma lista fixa de ferramentas.

Para cada demanda, determine:
- **ativos:** dados, credenciais, dinheiro, propriedade intelectual, disponibilidade e integridade;
- **atores:** usuários, operadores, serviços, agentes, fornecedores e possíveis atacantes;
- **fronteiras de confiança:** onde identidade, privilégio, rede, processo ou nível de confiança muda;
- **exposição:** interfaces públicas, integrações, arquivos, jobs, webhooks, modelos e ferramentas;
- **impacto:** consequência plausível de abuso ou falha;
- **evidência:** como demonstrar que o controle funciona.

Não aplique STRIDE mecanicamente a toda alteração. Use-o quando uma mudança introduzir ou alterar fronteiras de confiança, autenticação, autorização, dados sensíveis, integrações, execução de código, agentes ou exposição de rede. Para alterações pequenas, registre uma avaliação proporcional.

## Perfil de risco da mudança

| Perfil | Sinais | Profundidade mínima |
|---|---|---|
| R0 — Editorial | Documentação, texto ou metadados sem efeito executável | Revisão de conteúdo e links; sem pipeline especial |
| R1 — Rotineiro | Mudança interna de baixo impacto, sem nova fronteira, dado sensível ou privilégio | Lint, tipos, testes pertinentes, secret scan e revisão |
| R2 — Exposto | API, autenticação, autorização, integração externa, dependência nova, dado pessoal ou entrada não confiável | R1 + threat assessment, contratos/schema, testes negativos, SAST/SCA e revisão de segurança |
| R3 — Crítico | Dinheiro, identidade privilegiada, dados altamente sensíveis, execução dinâmica, isolamento, criptografia, infraestrutura crítica ou produção | R2 + threat model formal, revisão humana especializada, testes de abuso/fuzzing controlado, staging/DAST quando aplicável, plano de recuperação e gates de release reforçados |

O perfil é definido pela consequência potencial, não pelo tamanho do diff. Uma exceção reduzindo controles precisa de justificativa, responsável, escopo, validade e evidência; risco crítico não pode ser dispensado por conveniência.

## Controles por etapa

### G2 — Arquitetura e desenho

- Desenhe limites de confiança e fluxo de dados antes de implementar mudanças R2/R3.
- Para R2/R3, registre ameaças relevantes. STRIDE é uma técnica de enumeração, não um selo de conformidade: considere spoofing, tampering, repudiation, information disclosure, denial of service e elevation of privilege.
- Defina autenticação e autorização no ponto de aplicação. Escolha RBAC, ABAC ou política explícita conforme o domínio; não introduza um modelo complexo sem necessidade.
- Use menor privilégio para usuários, serviços, agentes, tokens, jobs e pipelines. Escopos devem ser específicos, revogáveis e separados por ambiente.
- Defina contratos de entrada/saída para APIs, eventos, jobs e ferramentas. Use OpenAPI, JSON Schema, Zod, Pydantic ou validação equivalente quando compatível com a stack.
- Valide dados na borda e mantenha invariantes no domínio. Validação de schema não substitui autorização, normalização, limites de tamanho ou validação semântica.
- Especifique comportamento para erro, timeout, retry, idempotência, rate limit e dados inválidos.
- Para agentes, trate ferramentas como capacidades explicitamente concedidas: cada ferramenta deve ter escopo, autorização, validação de argumentos e limites de efeitos colaterais.

**Evidência:** diagrama ou descrição das fronteiras, ameaças relevantes, contratos, matriz de permissões e decisões registradas.

### G3/G4 — Desenvolvimento local

- Execute secret scanning antes do commit e novamente no CI. Hooks locais reduzem vazamentos acidentais, mas podem ser ignorados; não são o único controle.
- Use formatter, linter, type checker e regras de segurança adequadas à linguagem. Modo estrito é preferível quando suportado, mas deve ser adotado com migração consciente.
- Teste entradas inválidas, limites, falhas de autorização e tentativas de acesso fora do escopo.
- Não grave secrets em código, fixtures, snapshots, prompts, logs ou arquivos versionados. Use valores fictícios nos testes.
- Assinatura de commits pode melhorar atribuição e integridade em equipes ou cadeias reguladas. Não é requisito universal para todo commit local; configure verificação e política de identidade antes de torná-la gate.
- O agente trabalha no perfil de sandbox definido em `docs/agent-security.md`; hooks não substituem isolamento.

**Evidência:** comandos locais, resultado de hooks/scanners, testes negativos e identidade do commit conforme política do projeto.

### G5 — CI e pull request

A pipeline executa os controles adequados à stack e ao perfil de risco:

| Controle | Quando aplicar | Exemplos | Regra |
|---|---|---|---|
| Secret scanning | Todo repositório com histórico versionado | Gitleaks, detect-secrets | Bloquear novo segredo confirmado; tratar histórico exposto como incidente |
| SAST | Código executável; aprofundar em R2/R3 | Semgrep, CodeQL, Bandit, análise nativa | Findings precisam de triagem; severidade e contexto definem bloqueio |
| SCA | Dependências de runtime/build | Dependabot, OSV-Scanner, Trivy, Snyk | Avaliar CVE, alcance real, versão corrigida e licença |
| Testes de contrato/schema | APIs, eventos, ferramentas e integrações | OpenAPI, JSON Schema, testes da stack | Rejeitar payload inválido de forma controlada |
| Fuzz/property testing | Parsers, serialização, protocolos, entradas complexas ou R3 | Hypothesis, Jazzer, libFuzzer, fast-check | Rodar com limites; não substituir testes determinísticos |
| IaC/container scanning | Quando houver IaC, imagens ou manifests | Checkov, Trivy, Hadolint | Verificar privilégios, exposição, imagens e configurações |
| Build | Todo artefato publicável | Build nativo e reprodutível | Artefato identificável por commit e execução |

- Não imponha todos os scanners a toda stack. Selecione pelo tipo de artefato e risco.
- Não trate ausência de findings como prova de segurança.
- Fixe versões e permissões dos workflows conforme risco; jobs de PR não recebem secrets de produção.
- Um finding pode ser falso positivo ou não explorável, mas a decisão precisa ser documentada com evidência.
- Mudanças em workflows, permissões, secrets e branch protection exigem revisão humana específica.

**Evidência:** checks vinculados ao commit, relatórios, triagem e exceções rastreáveis.

### G7 — Artefatos e cadeia de suprimentos

Para software que gera ou distribui artefatos, avalie:
- SBOM em CycloneDX ou SPDX para registrar componentes e versões;
- proveniência de build, vínculo entre commit, workflow e artefato;
- build em runner limpo/efêmero e dependências fixadas quando viável;
- imagens mínimas e sem ferramentas desnecessárias, sem escolher Alpine/Distroless cegamente quando compatibilidade ou depuração forem afetadas;
- assinatura e verificação de artefatos com Sigstore/Cosign quando houver distribuição, múltiplos ambientes, risco de adulteração ou exigência de compliance;
- política de deploy que aceite somente artefatos provenientes do pipeline confiável, quando a infraestrutura suportar essa garantia.

SLSA é um modelo incremental de maturidade da cadeia de build, não uma certificação obtida apenas por gerar SBOM ou assinar uma imagem. Declare o nível/garantia realmente alcançado.

**Evidência:** SBOM quando aplicável, identificador do build, proveniência, assinatura/verificação e política de promoção.

### G7 — Staging e validação dinâmica

- Staging deve reproduzir configurações e integrações relevantes sem copiar dados reais desnecessários.
- Use secrets de staging distintos, de escopo mínimo, provisionados pelo mecanismo de secrets do ambiente.
- Não mantenha secrets em arquivos versionados nem dependa de `.env` persistente no servidor. Arquivos locais de desenvolvimento podem existir com dados fictícios e exclusão do Git; produção deve usar secret manager ou mecanismo equivalente.
- Execute DAST contra alvos próprios/autorizados quando houver superfície HTTP relevante. OWASP ZAP ou scanners equivalentes podem verificar headers, autenticação, CORS e classes comuns de falha; Nuclei exige templates e escopo revisados.
- Teste abuso de rate limit, autorização e fluxos críticos sem gerar carga destrutiva.
- Para execução de código ou agentes dinâmicos, use sandbox proporcional: container rootless para risco comum; VM ou isolamento reforçado (por exemplo, gVisor/Firecracker) quando a ameaça justificar. Egress interno deve ser negado por padrão e liberado por necessidade explícita.
- DAST e testes dinâmicos não devem atingir produção sem autorização e plano de impacto.

**Evidência:** ambiente e escopo testados, relatórios, findings triados e secrets/isolamento verificados.

### G8 — Runtime e resposta

Para serviços expostos ou com dados relevantes, defina:
- rate limiting e proteção de abuso na camada mais próxima da borda que o produto controla; WAF é condicional à exposição, ameaça e infraestrutura;
- logs estruturados e eventos de auditoria com identidade, ação, recurso, resultado e correlação, sem registrar secrets ou payloads sensíveis desnecessários;
- redaction/mascaramento testado antes da ingestão e nos destinos de log;
- métricas, alertas e health checks ligados a impacto real;
- monitoramento de runtime e integridade de workloads quando houver containers, execução dinâmica ou criticidade que justifique ferramentas como Falco;
- retenção, acesso e descarte de logs compatíveis com finalidade e obrigações de privacidade;
- processo de incidente com contenção, revogação, preservação de evidências, avaliação de impacto, recuperação e aprendizado.

Não introduza RASP, WAF, SIEM ou tracing distribuído apenas por checklist. O controle deve responder a uma ameaça ou pergunta operacional identificada.

**Evidência:** runbook, eventos de auditoria, teste de redaction, alertas exercitados e responsáveis definidos.

## Critério de encerramento

Uma mudança está pronta quando:
1. os controles aplicáveis ao perfil foram executados;
2. findings foram corrigidos, aceitos formalmente ou marcados como bloqueio;
3. a evidência está ligada à versão/commit;
4. as permissões e secrets não excedem o necessário;
5. riscos residuais, testes não executados e limites conhecidos foram declarados.

**PASS** significa que há evidência. **N/A** exige motivo. **WAIVED** exige responsável e prazo. **BLOCKED** impede avanço quando o risco não foi resolvido ou aceito por quem tem autoridade.


## Criptografia e crypto-agility

Mudanças envolvendo criptografia, tokens, senhas, assinatura, KMS, certificados ou troca de chaves devem ser classificadas como alto risco (normalmente R3) e revisadas com a skill `sldc-crypto-agility-pqc`.

Consulte:
- `standards/cryptography/crypto-agility-pqc.md` para requisitos arquiteturais;
- `standards/cryptography/crypto-inventory.yaml` para inventário não secreto;
- `skills/sldc-crypto-agility-pqc/SKILL.md` para o procedimento de revisão.

Não assuma que um identificador híbrido, JWT/JWKS ou biblioteca oferece suporte PQC sem especificação, implementação e interoperabilidade verificadas. ML-KEM é encapsulamento de chaves; ML-DSA é assinatura; nenhum deles substitui sozinho o protocolo completo de proteção de dados.
