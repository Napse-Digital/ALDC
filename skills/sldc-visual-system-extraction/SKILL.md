---
name: sldc-visual-system-extraction
description: Analyze an authorized reference website using permitted browser inspection and scraping, derive a design specification, then independently implement a visually faithful experience.
metadata:
  invocation: implicit
  version: 1.0.0
---

# SLDC Visual System Extraction & Reconstruction

## Propósito
Transformar uma página ou conjunto de páginas de referência em uma especificação visual estruturada e implementar uma experiência independente com alta fidelidade visual.

Combina web scraping, engenharia reversa, design system, implementação e revisão. O alvo é reproduzir propriedades visuais e comportamentos observáveis dentro de um escopo autorizado, não obter código-fonte privado.

## Usar quando
- O usuário controla o site ou tem autorização para analisar e reproduzir os elementos solicitados.
- É necessário reconstruir interface a partir de páginas e evidências visuais.
- Um design system legado não está documentado.
- É necessário criar implementação compatível com referência visual sem depender da implementação original.

## Não usar quando
- O objetivo é phishing, impersonação, fraude ou captura de credenciais.
- Exige contornar login, paywall, CAPTCHA, DRM, bloqueios ou controles anti-bot.
- Não há autorização para reutilizar ativos, textos, fontes, marcas e ilustrações protegidos.

## Pré-condições
URLs e páginas no escopo; confirmação de propriedade/autorização; viewports prioritários; finalidade da reconstrução; projeto de destino e stack; assets licenciados; limites de requisição.

## Procedimento

### Fase A — Reconhecimento e captura
1. Registre URLs, data, viewport, browser e estado da página.
2. Use sitemap e navegação pública para delimitar páginas representativas.
3. Capture screenshots desktop e mobile para cada template.
4. Inspecione DOM renderizado e árvore de acessibilidade.
5. Inspecione estilos computados: tipografia, cor, dimensões, espaçamento, bordas, sombras e layout.
6. Identifique fontes, imagens, ícones e recursos; registre origem e licença.
7. Observe requests e recursos públicos necessários, sem enumerar endpoints privados.
8. Registre estados e interações visíveis com browser autorizado.
9. Respeite termos, limites e instruções de acesso; não contorne proteções.

### Fase B — Engenharia reversa visual
10. Separe padrões globais dos específicos de template.
11. Identifique header, navegação, container, grid, hero, seções, cards, botões, formulários, footer e overlays.
12. Registre escalas inferidas: tipografia, espaçamento, raios, bordas, sombras, largura máxima e breakpoints.
13. Documente hover, focus, active, disabled, loading, error, empty, selected e sticky quando observáveis.
14. Mapeie reflow, colapso de navegação, ordem de conteúdo e visibilidade em mobile.
15. Diferencie medidas observadas de aproximações inferidas.
16. Crie matriz de confiança: confirmado, inferido ou desconhecido.

### Fase C — Especificação
17. Crie tokens primitivos e semânticos; registre aproximações.
18. Defina tipografia, cores, superfícies, layout, spacing, shape, elevation e motion.
19. Especifique anatomia e variantes dos componentes recorrentes.
20. Documente templates e composição das páginas.
21. Liste assets reutilizáveis autorizados e substitutos para os demais.
22. Gere especificação implementável, tokens CSS/JSON e inventário de componentes.

### Fase D — Reconstrução independente
23. Traduza a especificação para a stack de destino.
24. Implemente fundamentos e componentes globais antes dos templates.
25. Use conteúdo e assets próprios, licenciados ou fornecidos pelo usuário.
26. Reproduza hierarquia, proporções, ritmo, layout e comportamento observável sem copiar código proprietário.
27. Não crie fluxos que imitem serviços de terceiros de modo enganoso.
28. Preserve acessibilidade, semântica, responsividade e performance.

### Fase E — Comparação
29. Capture o destino nos mesmos viewports e condições.
30. Compare screenshots lado a lado e por overlay/diff.
31. Compare geometria, alinhamento, tipografia, espaçamento, cor, recorte e densidade.
32. Compare interações e estados separadamente das screenshots.
33. Corrija primeiro estrutura, proporções, tipografia e espaçamento; depois detalhes.
34. Repita até os critérios de aceitação serem atingidos.
35. Registre diferenças intencionais e estados não observados.

## Ferramentas
| Ferramenta | Uso | Permissão |
|---|---|---|
| Browser DevTools | DOM, estilos e requests | Acesso autorizado |
| Playwright | Capturas e testes de interação | Navegação permitida |
| Scrapy/HTTP client | Coleta limitada | Escopo aprovado |
| BeautifulSoup/lxml | Parsing HTML | Conteúdo autorizado |
| Screenshot diff/overlay | Comparação visual | Capturas autorizadas |
| CSS/JSON design tokens | Especificação | Workspace de destino |
| Storybook | Validar componentes | Workspace de destino |

## Artefatos obrigatórios
- reference/manifest.md: URLs, páginas, viewports, data e condições.
- reference/evidence-matrix.md: observações, inferências, confiança e lacunas.
- design/reference-spec.md: regras visuais, layout, componentes e estados.
- design/tokens.json ou CSS variables: tokens extraídos/inferidos.
- design/component-inventory.md: componentes, variantes e comportamentos.
- validation/visual-comparison.md: diferenças, capturas e resultado por viewport.

Não armazene cookies, tokens, dados pessoais ou dumps desnecessários.

## Limites
Não use para phishing, impersonação ou fraude. Não contorne autenticação, paywall, CAPTCHA, DRM, controles anti-bot ou rate limits. Não faça scraping irrestrito. Não copie código, textos, imagens, ícones, fontes, marcas ou ativos protegidos sem autorização/licença. Não presuma que recurso acessível por URL pode ser reutilizado. Se direitos forem incertos, limite-se a padrões abstratos e crie direção visual independente.

## Validação
Páginas/viewports inventariados; tokens e componentes ligados a evidências; globais separados de templates; destino comparado nas mesmas condições; divergências críticas resolvidas ou justificadas; interações testadas; assets autorizados; acessibilidade e responsividade verificadas; nenhum bypass ou coleta excessiva.

## Saídas
Manifesto; matriz de evidências; design system extraído/inferido; inventário de componentes e páginas; implementação independente; comparação visual/funcional; limitações e riscos residuais.

## Recuperação
Se a referência mudar, versione manifesto e repita capturas afetadas. Se houver bloqueio ou dúvida de autorização, interrompa aquisição. Se uma inferência falhar, atualize evidência antes de ajustar tokens.

## Exemplo
Entrada: "Tenho autorização para reconstruir este site. Analise páginas públicas e derive tokens, componentes, breakpoints e estados para implementar uma versão independente."
Saída: manifesto, evidências, tokens, catálogo de componentes, templates, implementação responsiva e relatório de comparação.

## Histórico
- 2026-12-16: skill composta de scraping, engenharia reversa e reconstrução visual.
