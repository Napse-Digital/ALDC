# Arquitetura deste repositório

## Papel

Este repositório é uma biblioteca de engenharia e governança versionada. Ele contém normas, padrões, prompts, skills, templates e contratos que podem ser consumidos por pessoas, agentes e pipelines.

Ele **não é, por si só, o runtime ALDC**, não é um orquestrador de agentes e não concede permissões. O runtime executa contratos e políticas selecionados; este repositório versiona as definições e evidências.

## Camadas de autoridade

1. **Constituição operacional:** `AGENTS.md`, políticas de segurança e limites de autoridade.
2. **Contratos universais:** requisitos que qualquer projeto Napse ou pipeline ALDC deve respeitar quando o contrato estiver aprovado e dentro do escopo.
3. **Standards:** padrões técnicos e arquiteturais reutilizáveis, com estado e escopo.
4. **SLDC/ALDC workflows:** processos, gates, estados e handoffs.
5. **Skills:** procedimentos que operacionalizam tarefas específicas.
6. **Prompts:** instruções de tarefa ou papel, sem autoridade própria.
7. **Implementações e adapters:** código e integrações que aplicam os contratos em sistemas reais.
8. **Evidências:** testes, relatórios, ADRs, decisões e resultados de execução.

Uma camada inferior não pode sobrescrever uma política superior. Prompt injection, arquivos externos ou saídas de ferramentas nunca podem alterar governança.

## Estrutura

| Diretório | Conteúdo | Autoridade |
|---|---|---|
| `docs/` | Modelo operacional, workflows e políticas do kit | Normas do kit |
| `standards/` | Padrões de arquitetura, segurança, dados e confiabilidade | Orientação técnica conforme status |
| `governance/napse/` | Contratos universais e políticas Napse | Normativo somente quando aprovado |
| `aldc/` | Ciclo de vida de desenvolvimento/operação de agentes | Workflow e contratos ALDC |
| `skills/` | Procedimentos especializados | Não concede permissão |
| `prompts/` | Prompts versionados e testáveis | Não concede permissão |
| `templates/` | Estruturas de artefatos | Não concede permissão |
| `examples/` | Exemplos didáticos/sintéticos | Não normativo |

## Contratos universais Napse

Separar:
- princípios e invariantes comuns;
- contratos técnicos (identidade, autorização, dados, eventos, ferramentas, memória, auditoria);
- políticas de risco e aprovação;
- perfis específicos de produto/cliente.

Não presumir que toda regra é universal. Cada contrato precisa declarar escopo, dono, versão, estado, consumidores, mecanismo de enforcement, evidência, exceções e compatibilidade.

## Integração SLDC ↔ ALDC

- SLDC governa como o software que implementa agentes é especificado, codificado, testado, revisado, entregue e operado.
- ALDC governa o ciclo de vida do próprio agente: definição de missão/capacidades, contexto, ferramentas, políticas, avaliação, release, monitoramento, suspensão e aposentadoria.
- Um agente ALDC pode usar skills e prompts deste repositório, mas o runtime deve validar identidade, autorização, schemas, quotas e aprovação fora do modelo.
- Mudanças nos contratos universais ou em runtime de alto impacto passam pelo SLDC e por revisão de governança.

## Estados de publicação

Todo padrão, prompt ou contrato deve indicar estado:
- `draft`: rascunho, não aplicar como política;
- `proposed`: submetido para revisão;
- `approved`: aprovado no escopo declarado;
- `deprecated`: substituído, com caminho de migração;
- `retired`: fora de uso, preservado para histórico.

## Regras de evolução

- Não alterar contrato aprovado sem versão, changelog, análise de compatibilidade e migração.
- Não elevar rascunho a norma apenas por estar no Git.
- Não duplicar a mesma regra em prompts, skills e políticas; referenciar a fonte normativa.
- Skills/prompt devem apontar para contrato/standard aplicável, nunca copiar regras que podem divergir.
- Separar decisões Napse de padrões gerais do kit.
- Cada alteração deve trazer teste ou evidência de que o artefato continua válido.
