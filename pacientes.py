from datetime import datetime

def cpf_valido(cpf):
    return cpf.isdigit() and len(cpf) == 11

def data_valida(data):
    try:
        datetime.strptime(data, "%d/%m/%Y")
        return True
    except ValueError:
        return False


def cadastrar_paciente(dados):
    nome = input("Nome do paciente: ").strip()

    cpf = input("CPF do paciente (somente números): ").strip()
    if not cpf_valido(cpf):
        print("CPF inválido.")
        return

    if any(p["cpf"] == cpf for p in dados["pacientes"]):
        print("CPF já cadastrado.")
        return

    nascimento = input("Data de nascimento (DD/MM/AAAA): ").strip()
    if not data_valida(nascimento):
        print("Data inválida.")
        return

    telefone = input("Telefone: ").strip()

    tipo_sanguineo = input("Tipo sanguíneo (A+/A-/B+/B-/AB+/AB-/O+/O-): ").upper().strip()
    if tipo_sanguineo not in ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]:
        print("Tipo sanguíneo inválido.")
        return

    dados["pacientes"].append({
        "nome": nome,
        "cpf": cpf,
        "nascimento": nascimento,
        "telefone": telefone,
        "tipo_sanguineo": tipo_sanguineo
    })

    print("Paciente cadastrado com sucesso.")


def atualizar_paciente(dados):
    cpf = input("CPF do paciente a atualizar: ").strip()
    paciente = next((p for p in dados["pacientes"] if p["cpf"] == cpf), None)

    if not paciente:
        print("Paciente não encontrado.")
        return

    nome = input(f"Novo nome [{paciente['nome']}]: ").strip()
    telefone = input(f"Novo telefone [{paciente['telefone']}]: ").strip()

    if nome:
        paciente["nome"] = nome
    if telefone:
        paciente["telefone"] = telefone

    print("Paciente atualizado com sucesso.")


def remover_paciente(dados):
    cpf = input("CPF do paciente a remover: ").strip()
    paciente = next((p for p in dados["pacientes"] if p["cpf"] == cpf), None)

    if not paciente:
        print("Paciente não encontrado.")
        return

    dados["pacientes"].remove(paciente)
    dados["consultas"] = [c for c in dados["consultas"] if c["cpf"] != cpf]

    print("Paciente removido com sucesso.")
