---
name: sldc-reverse-engineering
description: Analyze an existing application or website as a black box to infer structure, behavior, interfaces and constraints for authorized maintenance or reimplementation.
metadata:
  invocation: implicit
  version: 1.0.0
---

# SLDC Reverse Engineering

## Propósito
Inferir como um sistema funciona a partir de evidências observáveis, separando fatos, hipóteses e desconhecidos.

## Usar quando
- Sistema legado sem documentação suficiente.
- Entender comportamento observável de aplicação.
- Substituir ou integrar produto existente.
- Mapear fluxos, rotas, estados e APIs observáveis.
- Há direitos ou autorização para analisar e reimplementar.

## Não usar quando
- Objetivo é obter código, segredos ou dados privados sem autorização.
- Exige contornar autenticação, DRM, controles de acesso ou proteções técnicas.
- Viola contrato, licença ou direitos de terceiros.

## Pré-condições
Sistema/URL/artefato no escopo; autorização; contas e dados de teste apropriados; limites de tráfego; objetivo da análise.

## Procedimento
1. Defina caixa-preta, escopo e exclusões.
2. Faça reconhecimento passivo de páginas, rotas, recursos e documentação pública.
3. Mapeie atores, entradas, saídas, estados, transições e erros.
4. Inspecione DOM, CSS, requests e assets acessíveis dentro das permissões.
5. Faça experimentos controlados em ambiente de teste, alterando uma variável por vez.
6. Infira módulos e responsabilidades somente com evidência.
7. Documente formatos, validações, eventos, estados e dependências.
8. Classifique conclusões como observadas, inferidas ou desconhecidas.
9. Confronte comportamento observado com documentação e expectativas.
10. Traduza requisitos em especificação independente.
11. Valide por testes de caracterização em ambiente autorizado.

## Ferramentas
| Ferramenta | Uso | Permissão |
|---|---|---|
| Browser DevTools | DOM, CSS, requests | Acesso autorizado |
| Playwright | Fluxos e estados | Ambiente/conta de teste |
| curl/httpie | Requests | Endpoint permitido |
| Source maps/build artifacts | Diagnóstico de artefatos próprios | Direitos sobre artefatos |
| Diagramas e fixtures | Registrar evidências | Workspace |

## Limites
Não extraia credenciais, tokens ou dados pessoais. Não contorne autenticação, DRM, rate limits ou controles. Não explore falhas nem execute ações destrutivas em sistemas de terceiros. Não copie código, textos, imagens, fontes ou marcas protegidas sem licença. Preserve origem das observações.

## Saídas
Mapa de páginas e fluxos; inventário de componentes e estados; contratos observáveis; matriz observado/inferido/desconhecido; especificação independente; testes de caracterização.

## Validação
Fluxos críticos reproduzíveis; hipóteses separadas de fatos; estados relevantes cobertos; escopo respeitado; reimplementação validada por critérios próprios.

## Recuperação
Se a referência mudar ou hipótese falhar, atualize evidências e repita somente experimentos afetados.

## Exemplo
Substituir um portal legado com acesso somente à aplicação em execução e documentação parcial.

## Histórico
- 2026-12-16: skill inicial de engenharia reversa autorizada.
