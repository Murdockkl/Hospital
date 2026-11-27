from datetime import datetime

def data_hora_valida(data, hora):
    try:
        datetime.strptime(f"{data} {hora}", "%d/%m/%Y %H:%M")
        return True
    except ValueError:
        return False


def agendar_consulta(dados):
    cpf = input("CPF do paciente: ").strip()
    if not any(p["cpf"] == cpf for p in dados["pacientes"]):
        print("Paciente não encontrado.")
        return

    crm = input("CRM do médico: ").strip()
    if not any(m["crm"] == crm for m in dados["medicos"]):
        print("Médico não encontrado.")
        return

    data = input("Data da consulta (DD/MM/AAAA): ").strip()
    hora = input("Hora da consulta (HH:MM): ").strip()

    if not data_hora_valida(data, hora):
        print("Data ou hora inválida.")
        return

    if any(c["crm"] == crm and c["data"] == data and c["hora"] == hora for c in dados["consultas"]):
        print("Esse médico já tem consulta nesse horário.")
        return

    novo_id = max((c["id"] for c in dados["consultas"]), default=0) + 1

    dados["consultas"].append({
        "id": novo_id,
        "cpf": cpf,
        "crm": crm,
        "data": data,
        "hora": hora
    })

    print(f"Consulta agendada com sucesso (ID {novo_id}).")


def cancelar_consulta(dados):
    entrada = input("ID da consulta a cancelar: ").strip()
    if not entrada.isdigit():
        print("ID inválido.")
        return

    consulta = next((c for c in dados["consultas"] if c["id"] == int(entrada)), None)

    if not consulta:
        print("Consulta não encontrada.")
        return

    dados["consultas"].remove(consulta)
    print("Consulta cancelada com sucesso.")
