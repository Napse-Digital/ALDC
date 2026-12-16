---
name: sldc-landing-page
description: Design, build and validate a conversion-focused landing page for one offer, campaign or product.
metadata:
  invocation: implicit
  version: 1.0.0
---

# SLDC Landing Page

## Propósito
Projetar e implementar uma landing page orientada a um objetivo principal, com proposta de valor clara, evidência, hierarquia de informação e experiência responsiva.

## Usar quando
- Uma oferta, produto ou campanha precisa de página de conversão.
- Validar proposta com audiência definida.
- Existe ação principal mensurável: cadastro, demonstração, compra, download ou contato.

## Não usar quando
- É necessário apresentar organização, áreas, história, governança e múltiplas jornadas; use site institucional.
- Não há oferta, público ou ação principal definidos.
- O pedido é reproduzir uma referência; combine com extração visual, respeitando direitos.

## Pré-condições
Público e aquisição; oferta e resultado prometido; provas disponíveis; CTA e conversão; identidade e stack; privacidade e analytics.

## Procedimento
1. Registre audiência, consciência do problema, oferta, objeções, provas e ação.
2. Pesquise com material fornecido e evidências; não invente depoimentos, números ou garantias.
3. Formule headline, subheadline e benefício central concretos.
4. Organize problema, proposta, mecanismo, benefícios, prova, objeções, CTA e informações legais conforme necessidade.
5. Faça wireframe antes do polimento visual.
6. Use design system existente ou defina tokens mínimos.
7. Implemente componentes semânticos, conteúdo realista, responsividade e estados do formulário.
8. Reduza fricção do CTA e explique o que acontece após a ação.
9. Valide teclado, contraste, labels, imagens, fontes, carregamento e Core Web Vitals relevantes.
10. Colete apenas dados necessários e trate consentimento quando aplicável.
11. Defina eventos mínimos de conversão, sem analytics invasivo por padrão.
12. Teste breakpoints, links, formulário, erro/sucesso e renderização real.

## Ferramentas
| Ferramenta | Uso | Permissão |
|---|---|---|
| Figma ou equivalente | Wireframe/direção visual | Workspace |
| Framework web existente | Implementação | Repositório |
| Playwright | Jornada e responsividade | Ambiente de teste |
| Lighthouse | Performance e acessibilidade indicativa | URL autorizada |
| Analytics aprovado | Conversão | Consentimento/configuração aprovados |

## Limites
Não invente prova social, resultados, escassez ou urgência. Não use dark patterns. Não publique copy, oferta, preço ou termos legais sem aprovação. Não adicione trackers sem autorização. Não faça deploy ou altere DNS sem gate explícito.

## Saídas
Brief; arquitetura de informação; wireframe; copy rastreável; página implementada; testes; checklist de publicação.

## Validação
CTA primário claro; claims verificados; layout mobile/desktop; formulários acessíveis; links e privacidade funcionais; performance e acessibilidade verificadas.

## Recuperação
Mantenha release anterior e rollback. Compare alterações com métricas reais sem alegar causalidade com amostras insuficientes.

## Exemplo
Landing page para captar solicitações de demonstração de produto B2B.

## Histórico
- 2026-12-16: skill inicial de landing pages.
