# Padrão de crypto-agility e prontidão pós-quântica

**Estado:** baseline proposta para revisão.  
**Escopo:** sistemas que armazenam, transmitem, verificam ou derivam material protegido criptograficamente.

Este padrão define propriedades arquiteturais, não uma lista universal de algoritmos obrigatórios. A skill operacional correspondente é `sldc-crypto-agility-pqc`.

## Propriedades exigidas

1. **Desacoplamento:** domínio e casos de uso dependem de portas criptográficas, não de bibliotecas concretas.
2. **Finalidade explícita:** encryption, signing, verification, key agreement, password hashing e hashing/MAC são capacidades distintas.
3. **Formatos evolutivos:** ciphertexts, assinaturas, tokens e registros de senha têm formatos versionados e identificadores de algoritmo adequados ao artefato.
4. **Política centralizada:** algoritmos e parâmetros permitidos são definidos por política/inventário, com allowlist e rejeição de downgrade.
5. **Gestão de chaves:** material secreto é externalizado; a aplicação usa referências e permissões mínimas.
6. **Compatibilidade temporal:** leitura/verificação de versões anteriores permanece disponível durante migração controlada.
7. **Auditabilidade:** usos criptográficos são inventariados e possuem responsável, finalidade e plano de ciclo de vida.
8. **PQC readiness:** dependências e formatos permitem transição; algoritmos pós-quânticos só são habilitados via protocolos e bibliotecas validados.

## Separação por finalidade

| Finalidade | Abstração | Dados/metadata esperados |
|---|---|---|
| Criptografia de dados | Encryption/decryption port | Envelope versionado, algoritmo, key reference, nonce/IV, ciphertext, tag, AAD/contexto |
| Assinatura | Sign/verify port | Algoritmo, key ID, formato, contexto e assinatura |
| Token | Token issuer/verifier ou JOSE adapter | Tipo/versão, algoritmo allowlisted, key ID, issuer/audience/expiry e claims |
| Senha | Password hasher/verifier | PHC ou formato equivalente, algoritmo, salt e parâmetros de custo |
| Key agreement/encapsulation | Key agreement port | Protocolo, parâmetros, versão, public key/ciphertext KEM e contexto |
| Hash/MAC | Hash/MAC port | Algoritmo, finalidade, encoding e parâmetros aplicáveis |

Não reutilize um envelope genérico de ciphertext para assinaturas, hashes de senha ou tokens. Metadados críticos devem ser autenticados e validados.

## Política de algoritmos

- Novas implementações usam algoritmos e bibliotecas atuais, mantidos e aprovados para o protocolo e jurisdição.
- AES-256-GCM e ChaCha20-Poly1305 são opções AEAD; nonce/IV deve ser único por chave conforme as exigências do algoritmo.
- Argon2id é preferido para password hashing quando suportado; bcrypt é alternativa de compatibilidade. Calibre custo no ambiente real e rehash quando política mudar.
- RSA, ECDSA, EdDSA e X25519 tradicionais não resistem a adversário quântico suficientemente capaz. Priorize inventariar e planejar migração de dados com longa confidencialidade.
- ML-KEM (FIPS 203) é KEM, não cifra de dados. ML-DSA (FIPS 204) é assinatura. Híbridos exigem protocolo/composição especificados e suporte real.
- SHA-1, MD5, DES e 3DES não devem ser selecionados para novas aplicações criptográficas. Avalie migração dos usos legados sem quebrar compatibilidade.
- Não escolha algoritmo apenas por nome, benchmark ou disponibilidade em uma biblioteca; avalie implementação, parâmetros, protocolo, manutenção, interoperabilidade e requisitos.

## Formato e migração

- Escreva dados novos usando a política ativa.
- Leia dados legados por adaptadores explícitos e allowlisted.
- Registre algoritmo/formato/key ID junto ao artefato protegido.
- Instrumente leitura por versão/chave para saber quando o legado deixou de ser usado.
- Migre por re-encryption, rehash ou re-signing quando aplicável.
- Só remova suporte legado após evidência de que nenhum dado válido depende dele e após backup/recuperação testados.
- Evite downgrade silencioso e fallback para algoritmo fraco.

## Inventário criptográfico

Use `crypto-inventory.yaml` como catálogo inicial. Atualize sempre que introduzir, remover ou alterar:
- algoritmo ou parâmetro;
- biblioteca/provedor;
- formato de payload;
- key reference/purpose;
- protocolo de troca ou assinatura;
- tipo de dado protegido;
- política de retenção ou migração.

O inventário não contém material secreto nem substitui varredura de código/dependências.

## Gates de revisão

- G2: finalidade, fluxo, abstrações, protocolo, formatos, política e ciclo de vida de chave definidos.
- G3/G4: testes de compatibilidade, validação de metadados, nonce, downgrade, rotação e erros.
- G5: análise de dependências e detecção de usos legados/hardcoded.
- G7: inventário/CBOM, proveniência e política de chave alinhados ao artefato.
- G8: monitoramento de uso de chaves antigas, falhas de decrypt/verify, rotação e incidente.

Mudanças de criptografia são normalmente R3 no perfil de risco do SLDC e exigem revisão especializada.

## Não objetivos

Este padrão não prescreve uma arquitetura universal de KMS, não implementa criptografia, não define protocolo híbrido próprio e não afirma conformidade automática com FIPS, NIST, SLSA ou qualquer certificação.
