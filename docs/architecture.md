# Política de arquitetura

## Comece pelo domínio

A arquitetura nasce do problema real, não do catálogo de tecnologias. Antes de desenhar serviços ou escolher frameworks, registre:

- atores e objetivos;
- vocabulário do domínio;
- entidades e relacionamentos;
- regras invariantes;
- comandos, consultas e transições de estado;
- dados sensíveis e requisitos de retenção;
- sistemas externos e contratos;
- limites de confiança;
- restrições de disponibilidade, latência, volume e custo.

O diagrama inicial pode ser um mapa de contexto, fluxo ou sequência simples. Escolha o menor artefato que exponha as fronteiras importantes.

## Esqueleto antes de implementação

A decisão técnica precisa deixar claro:
- componentes e suas responsabilidades;
- direção das dependências;
- limites de cada módulo ou serviço;
- contratos de entrada/saída;
- persistência e propriedade dos dados;
- tratamento de falhas e timeouts;
- configuração, secrets e ambientes;
- comandos de execução e testes.

O agente pode preencher detalhes locais dentro desse esqueleto aprovado. Não deve inventar estrutura transversal em cada tarefa.

## Monólito, monorepo e serviços

Não confunda três decisões distintas:

- **Monólito ou serviços:** trata da topologia de execução e implantação.
- **Monorepo ou multirepo:** trata da organização do código-fonte.
- **Módulos internos:** trata de fronteiras lógicas e dependências.

### Monólito modular como ponto de partida

Prefira um deploy e módulos bem delimitados quando:
- produto e equipe ainda são pequenos;
- domínio e fronteiras estão em evolução;
- consistência transacional importa;
- não há necessidade real de escala independente;
- operação simplificada reduz risco e custo.

Extraia um serviço quando existir uma razão operacional, organizacional, de isolamento, escala, disponibilidade ou tecnologia que compense a nova superfície de falha.

### Monorepo

Considere monorepo quando componentes:
- mudam juntos com frequência;
- compartilham contratos e tipos;
- precisam de testes cruzados;
- têm políticas de revisão e release relacionadas;
- se beneficiam de contexto compartilhado.

### Multirepo

Considere repositórios separados quando componentes:
- têm ciclos de release realmente independentes;
- têm equipes, acessos ou fronteiras de segurança diferentes;
- podem evoluir sem coordenação constante;
- precisam de distribuição e versionamento autônomos.

Nenhuma opção é regra universal. Escolha conforme a dependência real entre componentes.

## Registro de decisões

Use um ADR quando uma decisão:
- for cara de reverter;
- afetar várias partes do sistema;
- alterar contrato, dados, segurança ou operação;
- escolher uma dependência estrutural;
- resolver uma controvérsia que provavelmente retornará.

O ADR registra contexto, decisão, alternativas e consequências. Não precisa virar uma especificação extensa.

## Dependências e tecnologias

Para cada dependência relevante, responda:
1. Que problema concreto ela resolve?
2. Por que a stack atual não resolve adequadamente?
3. Qual o custo de manutenção, atualização e saída?
4. Quais são os riscos de segurança, licença e supply chain?
5. Como será testada e observada?
6. O que acontece se a biblioteca, serviço ou fornecedor ficar indisponível?

Não adicione tecnologias "para escalar depois". Quando a necessidade surgir, haverá dados para decidir.

## Interfaces e contratos

Defina contratos explícitos para:
- API externa;
- eventos e jobs assíncronos;
- formato e migração de dados;
- autenticação e autorização;
- erros, retries, idempotência e timeouts.

Mudanças incompatíveis devem ter estratégia de transição, observação do consumidor e plano de rollback.

## Quando a arquitetura precisa mudar

Uma proposta de refatoração deve apontar evidência:
- defeitos recorrentes;
- acoplamento que bloqueia mudanças;
- incidentes;
- custo de operação;
- limites de performance medidos;
- risco de segurança;
- dificuldade concreta de teste ou entrega.

Não faça refatoração apenas por gosto pessoal ou por preferência do agente.


## Segurança desde o desenho

Para mudanças que alterem fronteiras, dados, identidade, integrações ou execução, a arquitetura deve registrar antes da implementação:

- ativos e classificação dos dados;
- atores e trust boundaries;
- entradas e saídas não confiáveis;
- autenticação e autorização por ação/recurso;
- privilégios necessários para usuários, serviços, jobs e agentes;
- contratos e schemas de entrada/saída;
- falhas, timeouts, retries, idempotência e limites de consumo;
- ameaças relevantes e controles verificáveis.

Use STRIDE como técnica de enumeração quando a superfície justificar (normalmente R2/R3), não como formulário obrigatório para toda mudança. Consulte `docs/security-lifecycle.md` para perfis de risco e evidências por etapa.

Contrato definido não significa entrada confiável: valide schema e semântica na borda, aplique autorização no contexto do domínio e mantenha invariantes no núcleo. RBAC/ABAC são opções de implementação; o requisito é autorização explícita e menor privilégio, não adotar um modelo nominalmente.
