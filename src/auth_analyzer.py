import json
from pathlib import Path


DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "samples"
    / "auth-events.json"
)


def load_events():
    with DATA_FILE.open(encoding="utf-8") as file:
        return json.load(file)


def analyze_event(event):
    failures = event["failed_attempts"]
    successes = event["successful_attempts"]
    accounts = event["accounts"]

    if failures >= 20 and successes > 0:
        return (
            "Alta",
            "Atividade suspeita com autenticacao bem-sucedida."
        )

    if accounts >= 10 and failures >= 10:
        return (
            "Alta",
            "Possivel password spraying."
        )

    if failures >= 20:
        return (
            "Alta",
            "Possivel brute force."
        )

    if failures > 0:
        return (
            "Observacao",
            "Falhas de autenticacao requerem contexto."
        )

    return (
        "Informativa",
        "Nenhum indicador pelas regras atuais."
    )


def main():
    events = load_events()

    summary = {
        "Alta": 0,
        "Observacao": 0,
        "Informativa": 0
    }

    print("=" * 50)
    print("       AUTHENTICATION DEFENSE LAB")
    print("=" * 50)

    for event in events:
        severity, message = analyze_event(event)
        summary[severity] += 1

        print(f"\nEvento: {event['id']}")
        print(f"Origem: {event['source']}")
        print(f"Servico: {event['service']}")
        print(f"Contas: {event['accounts']}")
        print(f"Falhas: {event['failed_attempts']}")
        print(f"Sucessos: {event['successful_attempts']}")
        print(f"Severidade: {severity}")
        print(f"Resultado: {message}")

    print("\n" + "=" * 50)
    print("RELATORIO FINAL")
    print(f"Eventos analisados: {len(events)}")
    print(f"Alertas de alta severidade: {summary['Alta']}")
    print(f"Eventos em observacao: {summary['Observacao']}")
    print(f"Eventos informativos: {summary['Informativa']}")
    print("=" * 50)


if __name__ == "__main__":
    main()