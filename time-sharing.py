import time

clock_ms = float(input("Clock do processador (ms): "))
qtd_jobs = int(input("Quantidade de jobs: "))

jobs = []
for i in range(qtd_jobs):
    duracao = int(input(f"Duração do Job {i + 1}: "))
    jobs.append({"nome": f"Job {i + 1}", "restante": duracao})

pausa = clock_ms / 1000
ciclo = 0

while any(job["restante"] > 0 for job in jobs):
    for job in jobs:
        if job["restante"] > 0:
            time.sleep(pausa)
            ciclo += 1
            job["restante"] -= 1
            print(f"Ciclo {ciclo}: {job['nome']} executou | restante: {job['restante']}")

print("Fim da execução!")