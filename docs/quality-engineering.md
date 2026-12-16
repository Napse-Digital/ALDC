# Engenharia de qualidade

## Pirâmide de evidências

Use a combinação mínima capaz de verificar o risco da mudança:

| Camada | Verifica | Uso típico |
|---|---|---|
| Unitário | Regra ou transformação isolada | Domínio, validações, cálculos |
| Integração | Interação real entre componentes | Banco, filas, serviços internos |
| Contrato | Compatibilidade entre produtor e consumidor | APIs, eventos, schemas |
| E2E | Jornada completa observável | Fluxos críticos de usuário |
| Segurança | Propriedades e vulnerabilidades | Auth, autorização, input, secrets, dependências |
| Operacional | Comportamento em runtime | Health, métricas, alertas, rollback |

Não tente substituir todos os testes por E2E lentos. Não use unit tests para alegar que uma integração externa funciona.

## TDD por comportamento

Ciclo recomendado:
1. **Red:** escreva um teste que descreva o comportamento esperado e falhe pelo motivo correto.
2. **Green:** implemente o mínimo necessário para passar.
3. **Refactor:** melhore estrutura sem alterar o comportamento; rode novamente a suíte.

Para uma feature, inclua:
- caso normal;
- limites e valores inválidos;
- erro e timeout de dependências;
- autorização e acesso indevido;
- idempotência/retry, quando aplicável;
- regressões relacionadas.

TDD não significa criar testes artificiais para código que não contém comportamento. Documente quando uma mudança puramente editorial ou estrutural não exige testes específicos.

## Mocks, stubs e fakes

Use test doubles para isolar uma dependência lenta, instável, cara ou externa. Prefira:
- fake simples para simular comportamento controlado;
- stub para fornecer respostas;
- mock para verificar uma interação que faz parte do contrato.

Não mocke a lógica que o teste deveria verificar. Para banco, fila, serialização e contratos de integração, mantenha testes com implementações reais em ambiente controlado quando o risco justificar.

## Cobertura

Não use uma porcentagem global como prova de qualidade. O objetivo é cobrir:
- comportamento alterado;
- regras críticas de negócio;
- caminhos de autorização;
- falhas e limites;
- contratos e integrações afetadas.

Cobertura pode indicar áreas não exercitadas, mas não mede a qualidade das assertions nem a adequação dos cenários.

## Gates locais e de CI

Comandos locais e pipeline devem ser equivalentes. O perfil técnico do projeto define os comandos canônicos.

Ordem sugerida:
1. formatter;
2. lint;
3. typecheck/compilação;
4. testes unitários;
5. testes de integração e contrato;
6. E2E selecionados;
7. scanner de segredos;
8. dependências e análise estática;
9. build do artefato.

Falhas devem ser visíveis, com logs reproduzíveis. Não configure pipeline para ignorar silenciosamente um job essencial.

## Revisão de código

A revisão pergunta:
- a mudança resolve o problema real?
- o comportamento e os contratos estão explícitos?
- há caminho mais simples?
- há autorização e validação de entrada adequadas?
- erros, retries e concorrência foram tratados?
- dados e secrets estão protegidos?
- testes falham se a regressão reaparecer?
- logs revelam contexto suficiente sem expor dados?
- a mudança pode ser revertida?

Revisores automatizados ajudam a encontrar defeitos. A aprovação final exige uma pessoa responsável que entenda o domínio e o risco.

## Defeitos introduzidos por agentes

Ao encontrar erro:
1. classifique o defeito (requisito, contexto, arquitetura, implementação, teste, permissão ou ferramenta);
2. peça ao agente que explique a causa e proponha correção;
3. atualize instruções ou testes somente quando a regra for reutilizável;
4. registre uma skill apenas se o procedimento se repetir e tiver validação objetiva.

Não transforme cada correção pontual em regra global. Instruções acumuladas sem critério tornam o contexto contraditório.
