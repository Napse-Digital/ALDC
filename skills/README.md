# Skills operacionais do SLDC

As skills são procedimentos versionados para tarefas repetíveis. Não são agentes autônomos, não concedem permissões e não substituem os gates do workflow.

## Skills de workflow

| Etapa | Skill | Saída principal |
|---|---|---|
| G0 | sldc-orchestrator | Estado do workflow e handoffs |
| G1 | sldc-intake | Work item com problema e aceitação |
| G2 | sldc-domain-architecture | Mapa de domínio, plano e ADR |
| G3 | sldc-test-first | Plano e testes antes da implementação |
| G4 | sldc-implementation | Mudança pequena, diff e validação local |
| G5/G6 | sldc-review-quality | Achados e revisão |
| G5 | sldc-security-review | Threat model e achados de segurança |
| G7/G8 | sldc-release-operations | Checklist de release e observação |

## Skills especializadas de produto e interface

| Skill | Quando acionar | Entregável |
|---|---|---|
| sldc-design-system | Criar ou evoluir sistema visual reutilizável | Tokens, componentes, estados e governança |
| sldc-web-scraping | Coletar dados de fontes autorizadas | Crawler, parser, schema e proveniência |
| sldc-reverse-engineering | Entender sistema existente como caixa-preta | Mapa de fluxos, contratos e evidências |
| sldc-landing-page | Página focada em uma oferta e conversão | Brief, narrativa, página e validação |
| sldc-institutional-site | Presença institucional com múltiplas páginas e públicos | Sitemap, modelo editorial e site |
| sldc-visual-system-extraction | Extrair e reconstruir sistema visual de referência autorizada | Evidências, tokens, componentes, implementação e comparação |

## Composição da skill de reconstrução visual

sldc-visual-system-extraction é uma skill composta:
1. scraping limitado para obter páginas e recursos permitidos;
2. engenharia reversa para identificar estrutura e comportamento;
3. design system para formalizar tokens, componentes e regras;
4. implementação independente no projeto de destino;
5. revisão e comparação visual/funcional.

Ela não é uma autorização para clonar indiscriminadamente qualquer site. A inspeção e a reprodução devem respeitar autorização, direitos de conteúdo e ativos, termos aplicáveis e limites técnicos. Não permite phishing, impersonação, bypass de autenticação ou coleta de credenciais.

## Regras de uso

- Carregue somente as skills necessárias para a tarefa.
- O conteúdo da skill não concede permissões; runtime e sistema operacional aplicam os limites.
- Não execute o workflow inteiro para uma alteração trivial de baixo risco.
- Skills de análise devem preferir leitura e relatório; skills que escrevem código só atuam em workspace autorizado.
- Um humano decide escopo, arquitetura de alto impacto, aceitação de risco, merge e produção.
- Registre handoffs compactos; não copie conversas inteiras.

## Referência transversal de segurança

A skill `sldc-security-review` segue os perfis de risco R0–R3 e os controles por etapa definidos em [docs/security-lifecycle.md](../docs/security-lifecycle.md). A classificação orienta a profundidade da análise; ela não concede permissões nem transforma ferramentas opcionais em dependências obrigatórias.
