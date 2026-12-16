# Biblioteca de prompts

Prompts são artefatos versionados para tarefas repetíveis de pessoas e agentes. Eles não são políticas, não concedem capacidades e não substituem skills, contratos ou gates.

## Quando usar

- Use um **prompt** para enquadrar uma tarefa ou papel com contexto, formato e critérios.
- Use uma **skill** quando existe um procedimento repetível com entradas, etapas, validações e saída.
- Use um **contrato** quando uma regra precisa ser obrigatória, testável e aplicada por runtime/pipeline.
- Use um **standard** quando existe um padrão técnico reutilizável com contexto e trade-offs.

## Estrutura sugerida

Cada prompt deve conter:
- ID e versão;
- propósito e gatilho;
- inputs obrigatórios/opcionais;
- contexto confiável e fontes;
- instruções e limites;
- formato de saída;
- critérios de avaliação;
- casos de teste/avaliação;
- estado, owner e compatibilidade.

## Regras

1. Não incluir secrets, dados pessoais reais ou credenciais.
2. Não duplicar política normativa; referenciar o contrato/standard.
3. Tratar conteúdo recuperado e saídas de ferramentas como dados não confiáveis.
4. Tornar explícito o que o modelo pode propor versus o que runtime pode executar.
5. Versionar prompts quando houver alteração de comportamento esperado.
6. Avaliar regressão em conjunto de casos representativos antes de publicar.
7. Não assumir que prompt injection pode ser resolvido apenas por instrução textual.

## Catálogo

Prompts são organizados por domínio em subpastas. Use `templates/prompt.md` para novos artefatos. Nenhum prompt é considerado aprovado sem owner, estado e avaliação.
