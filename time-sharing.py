import time


def executar_time_sharing(clock_ms: float, tempo_job1: int, tempo_job2: int, quantum: int = 1) -> None:
    # Converte o clock de milissegundos para segundos para o sleep
    intervalo_seg = clock_ms / 1000.0

    restante = {
        "Job 1": max(0, tempo_job1),
        "Job 2": max(0, tempo_job2),
    }
    ordem = ["Job 1", "Job 2"]
    turno = 0
    ciclo_global = 0

    print("\n--- Iniciando simulação de Time-Sharing ---")
    print(f"Clock: {clock_ms} ms | Quantum: {quantum} unidade(s)\n")

    while restante["Job 1"] > 0 or restante["Job 2"] > 0:
        job_atual = ordem[turno % len(ordem)]
        turno += 1

        if restante[job_atual] <= 0:
            continue

        executado_no_turno = min(quantum, restante[job_atual])
        print(f"[{job_atual}] Recebeu o controle da CPU (restante: {restante[job_atual]})")

        for _ in range(executado_no_turno):
            ciclo_global += 1
            restante[job_atual] -= 1
            if intervalo_seg > 0:
                time.sleep(intervalo_seg)
            print(
                f"  Ciclo {ciclo_global} ({clock_ms} ms): {job_atual} executando... "
                f"restante = {restante[job_atual]}"
            )

        if restante[job_atual] > 0:
            print(f"[{job_atual}] Quantum encerrado. Devolvendo controle da CPU.\n")
        else:
            print(f"[{job_atual}] Concluído!\n")

    print("--- Todos os jobs foram finalizados! ---")


def main() -> None:
    try:
        clock_ms = float(input("Digite o clock do processador (em ms): "))
        tempo_job1 = int(input("Digite o tempo de duração do Job 1: "))
        tempo_job2 = int(input("Digite o tempo de duração do Job 2: "))

        if clock_ms <= 0 or tempo_job1 < 0 or tempo_job2 < 0:
            print("Use um clock maior que 0 e durações maiores ou iguais a 0.")
            return

        executar_time_sharing(clock_ms, tempo_job1, tempo_job2, quantum=1)
    except ValueError:
        print("Entrada inválida. Digite números válidos (ex.: 200 para clock e 4 para duração).")


if __name__ == "__main__":
    main()