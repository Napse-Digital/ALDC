---
name: sldc-implementation
description: Implementa uma fatia aprovada no workspace permitido, usando contexto versionado e validações frequentes. Use depois de domínio e testes definidos.
metadata:
  invocation: explicit
  version: 1.0.0
metadata:
  invocation: explicit
  version: 1.0.0
---

# SLDC Implementation

## Propósito

Implementar uma mudança pequena e explicável sem deixar o agente tomar decisões de produto ou ampliar o escopo.

## Entradas

- Work item aprovado;
- plano técnico e testes;
- `AGENTS.md` e perfil técnico;
- workspace isolado e permissões concedidas.

## Procedimento

1. Inspecione `git status`, branch e diff inicial.
2. Leia apenas contexto necessário da tarefa e registre arquivos relevantes.
3. Apresente plano curto de edição.
4. Implemente uma fatia coesa; não faça refatoração adicional sem justificativa e aprovação.
5. Execute testes próximos da alteração.
6. Ao encontrar falha, investigue a causa em vez de ignorar ou enfraquecer o teste.
7. Compare o diff com o plano e remova mudanças não relacionadas.
8. Atualize documentação, exemplos e fixtures afetados.
9. Execute os checks locais definidos no perfil do projeto.
10. Produza handoff com arquivos, comandos, resultados e riscos.

## Critérios de qualidade

- O diff atende apenas ao escopo aprovado.
- O comportamento tem testes pertinentes.
- Não foram adicionadas dependências ou abstrações sem aprovação.
- Nenhum segredo, dado pessoal ou arquivo fora do escopo foi incluído.
- As falhas e limitações são declaradas.

## Saída

Diff pronto para revisão humana, com validação local e resumo estruturado.

## Limites

Não faça merge, release ou deploy. Não acesse produção. Não execute migrations ou operações destrutivas sem aprovação explícita.
