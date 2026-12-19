# Authentication Defense Lab

## Sobre o projeto

Laboratório educacional desenvolvido em Python para o estudo de segurança de autenticação, identificação de atividades suspeitas e estratégias defensivas.

Projeto desenvolvido como parte de um desafio de cibersegurança da DIO.

## Objetivos

- Compreender ataques de força bruta.
- Compreender o conceito de password spraying.
- Identificar padrões suspeitos em registros de autenticação.
- Classificar eventos conforme sua severidade.
- Propor medidas de prevenção e mitigação.
- Considerar o contexto e a continuidade operacional.

## Conceitos estudados

### Brute Force

Categoria de ataques que busca descobrir credenciais por tentativa de combinações.

Referência MITRE ATT&CK: T1110.

### Password Spraying

Modalidade de ataque contra credenciais que envolve múltiplas contas.

Referência MITRE ATT&CK: T1110.003.

## Implementação

O projeto utiliza eventos fictícios armazenados em JSON e um analisador desenvolvido em Python.

O sistema classifica registros de autenticação e apresenta um relatório de atividades suspeitas.

A implementação é uma adaptação defensiva do desafio original. Não realiza tentativas reais de autenticação, ataques de força bruta ou conexões com serviços externos. Kali Linux e Medusa não foram utilizados nesta implementação.

## Estrutura

    dio-authentication-defense-lab/
    ├── docs/
    │   └── analysis.md
    ├── samples/
    │   └── auth-events.json
    ├── src/
    │   └── auth_analyzer.py
    ├── .gitignore
    └── README.md

## Como executar

Requisito: Python 3.

    python src/auth_analyzer.py

Não são necessárias dependências externas.

## Resultados obtidos

| Classificação | Quantidade |
|---|---:|
| Eventos analisados | 5 |
| Alertas de alta severidade | 3 |
| Eventos em observação | 1 |
| Eventos informativos | 1 |

- Cenários validados: 5/5.
- Execução concluída sem erros.

## Estratégias defensivas

- Autenticação multifator.
- Monitoramento de autenticações.
- Controle de acesso.
- Limitação de tentativas.
- Gestão de identidades.
- Resposta a incidentes.

## Limitações

O laboratório utiliza exclusivamente informações sintéticas.

As classificações são educacionais e não substituem ferramentas profissionais de segurança ou uma investigação de incidentes.

## Evidência de execução

![Resultado da análise](images/auth-analysis-results.png)
![Resultado da análise2](images/auth-analysis-results2.png)

## Referências

- https://attack.mitre.org/techniques/T1110/
- https://attack.mitre.org/techniques/T1110/003/
- https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
- https://docs.python.org/3/

## Autor

Hudson Matias

Projeto educacional de cibersegurança — DIO.