# Contexto, memória e skills de agentes

## Contexto de projeto

Contexto precisa ajudar o agente a localizar decisões e convenções sem transformar o prompt em uma cópia de toda a documentação.

### Camadas recomendadas

| Artefato | Conteúdo | Deve mudar quando |
|---|---|---|
| `AGENTS.md` | Regras estáveis, limites, comandos de entrada e links | Política do repositório muda |
| `docs/project-profile.md` | Stack, layout, comandos, serviços e ambientes | Perfil técnico muda |
| `docs/domain/` | Vocabulário, regras e fluxos de negócio | Domínio muda |
| `docs/adr/` | Decisões e consequências | Decisão relevante é tomada |
| `docs/runbooks/` | Procedimentos de operação e recuperação | Operação muda |
| `skills/*/SKILL.md` | Procedimentos repetíveis e delimitados | Processo melhora ou ferramentas mudam |

Mantenha o arquivo de entrada curto. Ele deve apontar para informações especializadas em vez de conter centenas de linhas de detalhes que não se aplicam a toda tarefa.

## Memória persistente

Comece com Markdown versionado e busca textual. Adicione indexação, embeddings ou serviço de memória apenas quando houver evidência de que localizar e manter contexto se tornou um gargalo.

Toda memória durável precisa:
- ter origem e data;
- distinguir fato, hipótese, decisão e pendência;
- apontar para fonte/ADR/issue quando possível;
- evitar segredos e dados pessoais desnecessários;
- ter responsável pela atualização;
- ser revisável e removível;
- não contradizer testes, contratos ou código atual.

A memória ajuda o agente a recuperar contexto. Não é fonte de verdade para comportamento de software.

### Sessões e handoff

Ao encerrar uma tarefa, deixe um handoff curto:
- objetivo e estado atual;
- decisões tomadas;
- arquivos relevantes;
- comandos executados e resultados;
- questões abertas e próximos bloqueios;
- branch/commit quando houver.

Não copie a conversa inteira. Preserve apenas informação necessária para retomar o trabalho.

### Concorrência

Se mais de um agente ou sessão escrever no mesmo projeto:
- prefira worktrees ou branches separadas;
- não permita escrita concorrente no mesmo arquivo sem coordenação;
- identifique dono da tarefa e arquivos sob edição;
- integre por revisão e testes;
- mantenha memória compartilhada com escrita serializada ou fluxo de merge.

Não presuma que dois agentes com o mesmo diretório estão isolados.

## Skills

Uma skill é um procedimento reutilizável e versionado, geralmente composto por um arquivo `SKILL.md` e, quando necessário, scripts e fixtures.

Crie uma skill somente quando:
- uma tarefa se repete;
- existe sequência clara de entradas, ações e saídas;
- a execução pode ser limitada por permissões;
- o resultado tem forma verificável;
- a manutenção compensa o custo de carregar mais instruções.

### Conteúdo mínimo de uma skill

1. Nome e propósito.
2. Gatilhos: quando usar e quando não usar.
3. Pré-condições e entradas.
4. Procedimento em passos.
5. Ferramentas e permissões necessárias.
6. Limites e operações proibidas.
7. Saídas esperadas e formato.
8. Critério de validação.
9. Tratamento de falha e rollback.
10. Exemplos representativos e testes.

Scripts devem ser pequenos, revisáveis e executados com os mesmos limites do agente. Uma skill não deve conter credenciais nem ampliar permissões implicitamente.

### Curadoria

- Não copie skills de terceiros sem revisão.
- Verifique origem, licença, instruções, scripts, rede e permissões.
- Prefira poucas skills específicas a uma biblioteca genérica carregada sempre.
- Não crie skill para uma tarefa única ou instrução que já cabe no work item.
- Versione mudanças e valide o comportamento após cada atualização.

## Convenções entre provedores

Use `AGENTS.md` como política neutra. Quando uma ferramenta exigir um arquivo próprio, crie um adaptador pequeno que aponte para este documento. Não mantenha versões divergentes de regras em CLAUDE.md, GEMINI.md, AGENTS.md e prompts globais.

As permissões reais devem ser aplicadas pelo runtime e pelo sistema operacional, não apenas descritas no arquivo de contexto.
