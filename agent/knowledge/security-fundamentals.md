# Fundamentos de segurança

## Tríade CIA
- **Confidencialidade:** só quem tem permissão acessa.
- **Integridade:** os dados não são alterados indevidamente.
- **Disponibilidade:** o sistema funciona quando necessário.

## Princípios
- Menor privilégio
- Defesa em profundidade
- Nunca confiar na entrada do usuário
- Não guardar segredos no código

## Falhas comuns (OWASP)
| Falha | Exemplo | Correção |
|---|---|---|
| Injeção de SQL | texto do usuário concatenado na consulta | consultas parametrizadas |
| Controle de acesso quebrado | ver dados de outro usuário mudando o ID | checar permissão no servidor |
| Falha criptográfica | senha em texto puro | hash com bcrypt ou Argon2 |
| XSS | entrada exibida como HTML | escapar a saída |
| Configuração insegura | login de root por SSH | `PermitRootLogin no` |
