---
name: sldc-crypto-agility-pqc
description: Avalia, projeta ou refatora sistemas criptográficos para desacoplar domínio de primitivas, permitir rotação de chaves/algoritmos e preparar migração pós-quântica com compatibilidade e evidência. Acione em autenticação, tokens, assinatura, criptografia, hashing de senhas, troca de chaves, dados cifrados ou revisão de crypto debt.
metadata:
  invocation: implicit
  version: 1.0.0
metadata:
  invocation: implicit
  version: 1.0.0
---

# Crypto-Agility & Post-Quantum Readiness Architect

## Objetivo

Projetar e revisar uso de criptografia para que a lógica de negócio não dependa de primitivas, tamanhos de chave, formatos de token ou fornecedores KMS específicos. Preservar leitura de dados legados, permitir rotação controlada e preparar migração pós-quântica sem prometer compatibilidade que o protocolo ou biblioteca ainda não oferece.

A skill é um procedimento de arquitetura e revisão. Não implementa criptografia própria, não cria algoritmos, não escolhe parâmetros sem contexto e não concede acesso a chaves.

## Quando acionar

- Nova feature de autenticação, sessão, token, assinatura ou webhook.
- Criptografia de dados em trânsito ou repouso.
- Hashing/verificação de senhas ou derivação de chaves.
- Integração com KMS, HSM, Vault ou secret manager.
- Migração de biblioteca, algoritmo, formato, key store ou fornecedor.
- Dados que precisam permanecer confidenciais por muitos anos (risco harvest-now/decrypt-later).
- Revisão de crypto debt, CBOM/inventário criptográfico ou readiness PQC.

Não acione para uso comum de hash não criptográfico, identificadores aleatórios não sensíveis ou mudanças sem superfície criptográfica.

## Regras arquiteturais

### 1. Separar domínio de primitivas

- Código de domínio, controllers e casos de uso não devem chamar diretamente bibliotecas criptográficas de baixo nível.
- Defina portas/interfaces pequenas por responsabilidade: `EncryptionService`, `SignatureService`, `KeyAgreementService`, `PasswordHasher`, `TokenSigner` ou equivalentes.
- Um adaptador implementa a porta usando biblioteca aprovada, KMS/HSM ou serviço externo.
- Evite um `CryptoProvider` monolítico com dezenas de métodos se interfaces menores reduzirem acoplamento e permissões.
- Não esconda decisões de protocolo dentro de um helper genérico. Algoritmo, formato, contexto de uso e política devem ser explícitos e revisáveis.
- Nunca implemente primitivas criptográficas próprias; use bibliotecas e protocolos reconhecidos.

### 2. Formatos auto-descritivos e versionados

Para ciphertext, assinatura e artefatos verificáveis persistidos, defina envelopes versionados que identifiquem o formato e os parâmetros necessários à leitura. Conforme o caso, inclua:
- versão do envelope/formato;
- identificador inequívoco do algoritmo e parâmetros;
- `kid` ou referência à chave/versão no KMS;
- nonce/IV e tag de autenticação, quando aplicáveis;
- ciphertext ou assinatura;
- contexto de uso, versão de protocolo e metadados autenticados necessários.

Metadados que influenciam interpretação devem ser autenticados (por exemplo, AAD em AEAD) ou cobertos pela assinatura. Não aceite `alg` fornecido livremente por usuário/token sem allowlist e política local. Evite downgrade e confusão de algoritmo.

**Não force o mesmo envelope a todos os artefatos:**
- Ciphertext AEAD precisa de nonce, ciphertext e tag, além de algoritmo e referência de chave.
- Assinaturas precisam de algoritmo, key ID, formato e contexto de assinatura; não precisam de IV.
- Hash de senha deve usar formato de hash auto-descritivo apropriado (por exemplo, PHC string) com algoritmo, salt e parâmetros; não use envelope de ciphertext.
- Hashes de integridade e MACs têm semânticas diferentes de criptografia e assinatura.

### 3. Chaves, rotação e ciclo de vida

- Armazene material de chave em KMS/HSM/secret manager apropriado; configuração da aplicação guarda políticas e referências, não chaves privadas em texto claro.
- Não espalhe nomes de algoritmos, key sizes, IDs e decisões por strings arbitrárias em lógica de negócio. Centralize política e inventário.
- Separe chaves por finalidade, ambiente, tenant e domínio de impacto quando necessário.
- Planeje criação, ativação, distribuição, rotação, revogação, expiração, backup e destruição.
- Leitura/verificação deve suportar chaves anteriores enquanto existirem dados/artefatos válidos que dependam delas. Escrita nova usa a política ativa.
- A sobreposição de chaves antigas e novas é uma estratégia de migração, não uma regra de manter sempre duas chaves ativas para qualquer sistema.
- Defina re-encryption/rehash/re-signing progressivo ou por lote, telemetria de uso de chave antiga e critério de encerramento.
- Não coloque segredos ou material privado em prompts, logs, testes, fixtures ou metadados públicos.

### 4. Seleção de algoritmos e prontidão pós-quântica

A seleção é feita por protocolo, biblioteca suportada, ameaça, interoperabilidade e requisitos regulatórios; não por uma lista fixa de strings.

- **Criptografia simétrica:** AES-256-GCM e ChaCha20-Poly1305 são opções modernas de AEAD. A segurança depende também de nonce único por chave, implementação correta e gestão de chaves.
- **Hashing de senhas:** Argon2id é uma opção preferida quando suportada; bcrypt pode ser necessário por compatibilidade. Parâmetros devem ser calibrados, armazenados no formato adequado e reavaliados com migração/rehash.
- **Troca/encapsulamento de chaves:** X25519 e RSA são vulneráveis a um adversário quântico suficientemente capaz. ML-KEM (FIPS 203), incluindo ML-KEM-768, é um mecanismo padronizado de encapsulamento de chaves; não é cifra de dados. Combine com AEAD para proteger dados.
- **Híbridos:** use combinações clássicas + PQC somente por protocolo e composição especificados, com análise de downgrade, transcript binding, interoperabilidade e suporte real das bibliotecas. Não invente identificadores como `HYBRID-X25519-MLKEM768` sem uma especificação/protocolo acordado.
- **Assinaturas:** ML-DSA (FIPS 204) é uma família padronizada de assinatura pós-quântica. Ed25519/ECDSA/RSA tradicionais não oferecem resistência a um adversário quântico capaz. Verificação híbrida/combinada requer formato, política e protocolo explícitos; não presuma que JWKS ou JWT suportam automaticamente assinaturas compostas.
- **Hashes:** a ameaça quântica a funções hash é diferente da quebra de criptografia assimétrica; avalie margem de segurança e uso. SHA-1 e MD5 devem ser tratados como legados inadequados para novas aplicações criptográficas; DES/3DES também devem ser retirados conforme contexto e requisitos.
- **Harvest now, decrypt later:** priorize inventário e migração de dados cuja confidencialidade precisa durar mais que o horizonte de migração.

Não anuncie “PQC-ready” apenas por adicionar ML-KEM/ML-DSA ao catálogo. Prontidão exige inventário, dependências suportadas, formatos migráveis, interoperabilidade, política de chaves, plano de rollout e testes.

### 5. Inventário criptográfico / CBOM

Mantenha um inventário versionado, por exemplo `standards/cryptography/crypto-inventory.yaml` ou `crypto.config.json`, com:
- finalidade e fluxo de dados;
- algoritmo, parâmetros e formato;
- biblioteca/provedor e versão;
- key reference/identificador público, nunca segredo;
- locais de uso e dados persistidos;
- classificação de dados e horizonte de confidencialidade;
- compatibilidade/legado e plano de migração;
- proprietário, estado e data de revisão.

Diferencie inventário declarado de uso observado no código/build. Um CBOM útil deve ser verificável e atualizado; não é apenas um arquivo de configuração que ninguém consulta.

## Procedimento de revisão

1. Identifique os dados, ativos, atores, fluxos e ameaças criptográficas.
2. Localize todos os usos: TLS, tokens, cookies, senhas, campos cifrados, backups, webhooks, assinatura de artefatos, certificados, KMS e dependências.
3. Classifique a finalidade: confidencialidade, integridade, autenticação, não repúdio, derivação, password hashing ou key agreement.
4. Identifique chamadas diretas a primitivas em domínio/controllers/casos de uso e hardcodes de algoritmo, tamanho, curva, nonce ou key ID.
5. Verifique envelope/formato, autenticação de metadados, validação de algoritmo, proteção contra downgrade e compatibilidade de leitura.
6. Verifique ciclo de vida de chave: geração, armazenamento, acesso, rotação, revogação, recuperação e destruição.
7. Avalie criptografia legada e exposição harvest-now/decrypt-later.
8. Avalie suporte real de biblioteca, protocolo e fornecedor a ML-KEM/ML-DSA ou modo híbrido; não deduza suporte pela existência de um nome em documentação.
9. Proponha arquitetura de portas/adaptadores e plano de migração com leitura antiga/escrita nova, telemetria, rollback e critério de remoção do legado.
10. Atualize o inventário criptográfico e testes de compatibilidade.
11. Classifique achados e indique evidências; não altere produção nem chaves sem autorização.

## Gatilhos de bloqueio

Bloqueie ou escale para revisão especializada quando:
- chaves privadas ou segredos estiverem no código, logs ou prompts;
- nonce de AEAD puder ser reutilizado sob a mesma chave;
- algoritmo for controlado por entrada não confiável sem allowlist;
- downgrade, troca de chave ou confusão de finalidade for possível;
- dado crítico depender de algoritmo/protocolo sem caminho de migração;
- código implemente primitivas próprias;
- migração puder tornar dados irrecuperáveis sem backup/estratégia testada.

## Saída esperada

1. Resumo e escopo criptográfico.
2. Inventário de usos, algoritmos, formatos, chaves e bibliotecas.
3. Acoplamentos encontrados e riscos.
4. Portas/adaptadores e política recomendada.
5. Plano de rotação/migração legado → atual → PQC quando aplicável.
6. Compatibilidade, testes, rollout, rollback e métricas.
7. Atualização proposta para CBOM/inventário.
8. Status: PASS, BLOCKED, WAIVED ou N/A com evidências.

## Limites

Não gere chaves de produção, não solicite ou exponha segredos, não rode migração criptográfica destrutiva, não altere KMS/HSM, não assine artefatos reais e não substitua bibliotecas/protocolos sem aprovação. Para desenho de protocolo, implementação criptográfica sensível ou decisão de conformidade, exija revisão especializada.
