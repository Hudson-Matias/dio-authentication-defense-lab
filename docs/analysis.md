# Análise de eventos de autenticação

## Contexto

O laboratório utiliza registros sintéticos para estudar indicadores de ataques contra mecanismos de autenticação.

## Análise dos cenários

| Origem | Serviço | Falhas | Sucessos | Classificação |
|---|---|---:|---:|---|
| A | FTP | 45 | 0 | Possível brute force |
| B | SMB | 30 | 0 | Possível password spraying |
| C | WEB | 3 | 1 | Necessidade de contexto |
| D | ERP | 0 | 12 | Sem indicador identificado |
| E | WEB | 67 | 1 | Investigação prioritária |

## Priorização

O evento E merece atenção especial devido à presença de numerosas falhas e uma autenticação bem-sucedida na mesma janela de observação.

Entretanto, isso não comprova comprometimento da conta.

É necessário investigar:

- Qual conta foi utilizada.
- Origem da autenticação.
- Horário dos eventos.
- Histórico de atividades.
- Permissões da conta.
- Criticidade do sistema afetado.

## Medidas defensivas

- Autenticação multifator (MFA).
- Limitação de tentativas de autenticação.
- Políticas de bloqueio de contas proporcionais ao risco.
- Monitoramento e correlação de logs.
- Princípio do menor privilégio.
- Revisão de acessos.

## Continuidade operacional

A identificação de atividades suspeitas não implica necessariamente a interrupção de um sistema.

As medidas de contenção devem considerar o risco, o impacto empresarial e a disponibilidade dos serviços.

## Limitações

Os dados são fictícios e as regras são simplificadas para fins educacionais.

Os alertas representam hipóteses de investigação, não confirmações de ataques ou comprometimento.