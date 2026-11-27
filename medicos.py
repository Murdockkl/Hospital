ESPECIALIDADES = ["Clínico Geral", "Cardiologia", "Pediatria", "Ortopedia", "Dermatologia", "Neurologia"]

def cadastrar_medico(dados):
    nome = input("Nome do médico: ").strip()

    crm = input("CRM (somente números): ").strip()
    if not crm.isdigit():
        print("CRM inválido.")
        return

    if any(m["crm"] == crm for m in dados["medicos"]):
        print("CRM já cadastrado.")
        return

    print("Especialidades:", ", ".join(ESPECIALIDADES))
    especialidade = input("Especialidade: ").strip().title()
    if especialidade not in ESPECIALIDADES:
        print("Especialidade inválida.")
        return

    dados["medicos"].append({
        "nome": nome,
        "crm": crm,
        "especialidade": especialidade
    })

    print("Médico cadastrado com sucesso.")


def atualizar_medico(dados):
    crm = input("CRM do médico a atualizar: ").strip()
    medico = next((m for m in dados["medicos"] if m["crm"] == crm), None)

    if not medico:
        print("Médico não encontrado.")
        return

    nome = input(f"Novo nome [{medico['nome']}]: ").strip()
    especialidade = input(f"Nova especialidade [{medico['especialidade']}]: ").strip().title()

    if nome:
        medico["nome"] = nome
    if especialidade:
        if especialidade not in ESPECIALIDADES:
            print("Especialidade inválida.")
            return
        medico["especialidade"] = especialidade

    print("Médico atualizado com sucesso.")


def remover_medico(dados):
    crm = input("CRM do médico a remover: ").strip()
    medico = next((m for m in dados["medicos"] if m["crm"] == crm), None)

    if not medico:
        print("Médico não encontrado.")
        return

    dados["medicos"].remove(medico)
    dados["consultas"] = [c for c in dados["consultas"] if c["crm"] != crm]

    print("Médico removido com sucesso.")
