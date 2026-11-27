def listar_pacientes(dados):
    if not dados["pacientes"]:
        print("Nenhum paciente cadastrado.")
        return

    for p in dados["pacientes"]:
        print(f"{p['nome']} - CPF: {p['cpf']} - Tel: {p['telefone']} - Sangue: {p['tipo_sanguineo']}")


def listar_medicos(dados):
    if not dados["medicos"]:
        print("Nenhum médico cadastrado.")
        return

    for m in dados["medicos"]:
        print(f"{m['nome']} - CRM: {m['crm']} - {m['especialidade']}")


def listar_consultas(dados):
    if not dados["consultas"]:
        print("Nenhuma consulta agendada.")
        return

    for c in dados["consultas"]:
        paciente = next((p for p in dados["pacientes"] if p["cpf"] == c["cpf"]), None)
        medico = next((m for m in dados["medicos"] if m["crm"] == c["crm"]), None)
        nome_p = paciente["nome"] if paciente else "Desconhecido"
        nome_m = medico["nome"] if medico else "Desconhecido"
        print(f"[{c['id']}] {c['data']} {c['hora']} - Paciente: {nome_p} - Dr(a). {nome_m}")


def ranking_medicos(dados):
    if not dados["consultas"]:
        print("Nenhuma consulta agendada.")
        return

    contador = {}
    for c in dados["consultas"]:
        contador[c["crm"]] = contador.get(c["crm"], 0) + 1

    print("\nRanking de médicos por consultas:")
    for crm, total in sorted(contador.items(), key=lambda x: x[1], reverse=True):
        medico = next((m for m in dados["medicos"] if m["crm"] == crm), None)
        nome = medico["nome"] if medico else "Desconhecido"
        print(f"{nome} - {total} consultas")
