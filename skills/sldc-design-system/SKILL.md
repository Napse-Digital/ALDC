---
name: sldc-design-system
description: Define, audit, document, implement or evolve a reusable design system across digital products.
metadata:
  invocation: implicit
  version: 1.0.0
metadata:
  invocation: implicit
  version: 1.0.0
---

# SLDC Design System Engineering

## Propósito
Construir um sistema visual e de interação coerente, implementável, acessível e sustentável. Inclui fundamentos, decisões, regras de composição, documentação e validação.

## Usar quando
- Criar ou auditar um design system.
- Consolidar componentes duplicados.
- Definir tokens, tipografia, cores, espaçamento, grid, elevação, movimento ou estados.
- Criar padrões responsivos e acessíveis.

## Não usar quando
- A tarefa é uma página isolada sem intenção de reutilização.
- O objetivo é analisar e reconstruir uma referência visual específica; combine com a skill de extração visual.

## Pré-condições
- Objetivos do produto, público e contexto de uso.
- Identidade visual e ativos autorizados.
- Stack, requisitos de acessibilidade e interfaces existentes.

## Procedimento
1. Inventarie telas, componentes, estilos, estados e breakpoints existentes.
2. Registre princípios visuais e comportamentais observáveis.
3. Defina tokens primitivos e semânticos para cor, tipografia, espaçamento, dimensões, bordas, sombras, camadas e movimento.
4. Separe tokens por função semântica de valores primitivos; evite nomes semânticos dependentes de aparência.
5. Defina escala tipográfica, line-height, largura de leitura e fallback; confirme licença das fontes.
6. Estabeleça containers, grid, gutters, densidade e breakpoints.
7. Especifique componentes recorrentes: anatomia, variantes, tamanhos, slots, estados e composição.
8. Documente hover, focus-visible, active, disabled, loading, error, empty e selected quando aplicáveis.
9. Valide HTML semântico, teclado, foco, contraste, nomes acessíveis e redução de movimento.
10. Implemente tokens na stack existente sem duplicar fontes de verdade.
11. Documente propósito, uso correto/incorreto, exemplos e limites.
12. Defina versionamento, depreciação, contribuição e compatibilidade.

## Ferramentas
| Ferramenta | Uso | Permissão |
|---|---|---|
| Figma ou equivalente | Especificação visual | Arquivos autorizados |
| Storybook ou equivalente | Catálogo de componentes | Workspace |
| CSS variables/design tokens | Tokens implementáveis | Escrita no projeto |
| Playwright | Testes visuais e responsivos | Browser de teste |
| axe-core | Acessibilidade automatizada | Ambiente de teste |
| Lighthouse | Diagnóstico de qualidade | URL autorizada |

## Limites
- Não invente identidade de marca sem autorização.
- Não copie ativos, fontes, ilustrações, logotipos ou conteúdo proprietário.
- Não trate screenshots como especificação completa.
- Não crie componentes sem padrão de uso demonstrável.
- Mudanças amplas de marca ou arquitetura visual exigem aprovação humana.

## Saídas
Inventário, princípios, tokens, especificações de componentes, exemplos de composição, documentação de acessibilidade e plano de migração.

## Validação
Tokens semânticos consistentes; estados documentados; layouts responsivos; teclado funcional; contraste verificado; documentação alinhada à implementação; testes visuais nos componentes críticos.

## Recuperação
Reverta tokens/componentes por versão, preserve compatibilidade e registre exceções temporárias com responsável e prazo.

## Exemplo
Entrada: consolidar botões, campos e formulários divergentes em três áreas do produto.
Saída: inventário, tokens compartilhados, componentes documentados e plano de migração.

## Histórico
- 2026-12-16: skill inicial de engenharia de design system.
