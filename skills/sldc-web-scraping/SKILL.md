---
name: sldc-web-scraping
description: Plan and implement reliable, respectful web data extraction from authorized public or owned sources.
metadata:
  invocation: implicit
  version: 1.0.0
---

# SLDC Web Scraping

## Propósito
Extrair dados web de forma reproduzível, proporcional, rastreável e compatível com as permissões e regras aplicáveis à fonte.

## Usar quando
- Coletar dados de sites próprios ou fontes públicas cuja coleta seja permitida.
- Construir crawler, scraper ou pipeline de ingestão.
- Monitorar mudanças em páginas autorizadas.
- Extrair conteúdo estruturado de HTML, feeds ou APIs públicas documentadas.

## Não usar quando
- A coleta não está autorizada.
- Exige contornar login, paywall, CAPTCHA, controles anti-bot ou restrições técnicas.
- Envolve dados pessoais sensíveis, credenciais ou conteúdo privado sem base e autorização.
- API oficial ou exportação autorizada atende melhor.

## Pré-condições
Domínios e URLs no escopo; finalidade e campos necessários; autorização e regras conhecidas; retenção/minimização; limites de taxa.

## Procedimento
1. Liste domínios, caminhos, tipos de página e campos necessários.
2. Verifique termos aplicáveis, robots.txt como sinal operacional, direitos sobre conteúdo, privacidade e autorização. Robots.txt não é licença.
3. Prefira API oficial, feed, sitemap ou exportação.
4. Inspecione estrutura, paginação, conteúdo renderizado, idioma e encoding.
5. Implemente user-agent identificável, rate limiting, backoff, timeout, retries limitados e cache/ETag.
6. Separe aquisição de parsing; valide campos obrigatórios.
7. Normalize datas, moeda, URLs, espaços e identificadores para schema explícito.
8. Registre URL de origem, timestamp, versão do parser e identificador do registro.
9. Trate registros incompletos, duplicatas, mudanças de schema e indisponibilidade.
10. Minimize campos e defina retenção.
11. Registre volume, latência, falhas e taxa de registros inválidos sem dados sensíveis.
12. Interrompa coleta se a fonte alterar permissões ou sinalizar bloqueio.

## Ferramentas
| Ferramenta | Uso | Permissão |
|---|---|---|
| HTTP client | Obter páginas e APIs | Domínio autorizado |
| BeautifulSoup/lxml/Cheerio | Parsing HTML | Conteúdo obtido legalmente |
| Scrapy | Crawling estruturado | Escopo aprovado |
| Playwright | Páginas renderizadas | Browser e domínio autorizados |
| SQLite/PostgreSQL | Persistência | Schema aprovado |

## Limites
Não evada autenticação, paywalls, CAPTCHA, bloqueios ou rate limits. Não falsifique identidade. Não enumere endpoints privados. Não colete além da finalidade. Não assuma que conteúdo público pode ser republicado. Pare diante de proibição, bloqueio ou impacto no serviço.

## Saídas
Escopo e avaliação de autorização; schema; crawler/parser; limites e retries; dataset de amostra sanitizado; relatório de qualidade e proveniência.

## Validação
Taxa respeitada; fixtures cobrem variações; duplicatas e ausências tratadas; retries limitados; dados correspondem ao schema; retenção documentada.

## Recuperação
Interrompa o job, preserve logs técnicos sem conteúdo sensível e retome somente após revisar causa, autorização e limites.

## Exemplo
Extrair títulos, datas e links de uma seção pública autorizada do próprio site, com parser testado e relatório de registros válidos.

## Histórico
- 2026-12-16: skill inicial de scraping responsável.
