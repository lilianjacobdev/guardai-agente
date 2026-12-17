# GuardAI: agente de cibersegurança e análise de vulnerabilidades

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para o desafio de projeto da DIO. O agente atua como mentor de AppSec: entende o contexto, identifica a falha, classifica o risco e orienta a correção.

## O que foi adicionado
| Arquivo | Mudança |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | nova skill de análise de vulnerabilidades |
| `agent/knowledge/security-fundamentals.md` | base de conhecimento de segurança |
| `agent/persona.md` | modo GuardAI |
| `AGENTS.md` | registro da skill e da base de conhecimento |
| `examples/login_vulneravel.py` | exemplo para teste |

## Como usar
Com o [Hermes](https://hermes-agent.nousresearch.com/docs) instalado, abra o terminal na pasta do projeto, rode `hermes` e peça:

> Leia skills/vulnerability-analysis/SKILL.md e analise examples/login_vulneravel.py

## Uso responsável
Somente para estudo e sistemas com autorização.

A documentação do projeto base está em [README_ORIGINAL.md](README_ORIGINAL.md).

## Evidência de teste
Análise feita pelo agente no Hermes:

![Análise do login vulnerável](evidencias/analise.png)
