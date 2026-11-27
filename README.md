# Sistema de Gerenciamento de Hospital

Programa em Python, feito para rodar no terminal, que simula o cadastro e o controle básico de um hospital: pacientes, médicos e consultas. Os dados ficam salvos em um arquivo JSON, então continuam lá quando o programa é fechado e aberto de novo.

## Como executar

Requisitos: Python 3.8 ou superior. Não precisa instalar nenhuma biblioteca.

```
python main.py
```

## O que o programa faz

**Pacientes**
- Cadastrar (nome, CPF, data de nascimento, telefone e tipo sanguíneo)
- Listar
- Atualizar (nome e telefone)
- Remover

**Médicos**
- Cadastrar (nome, CRM e especialidade)
- Listar
- Atualizar (nome e especialidade)
- Remover

**Consultas**
- Agendar (paciente + médico + data + hora)
- Listar
- Cancelar (pelo ID da consulta)

**Relatórios**
- Listar pacientes
- Listar médicos
- Listar consultas
- Ranking de médicos por número de consultas

## Regras e validações

- O CPF precisa ter exatamente 11 números e não pode se repetir.
- O CRM precisa ter só números e não pode se repetir.
- A data precisa existir de verdade (DD/MM/AAAA) e a hora segue o formato HH:MM.
- O tipo sanguíneo precisa ser A+, A-, B+, B-, AB+, AB-, O+ ou O-.
- A especialidade precisa ser uma das listadas: Clínico Geral, Cardiologia, Pediatria, Ortopedia, Dermatologia ou Neurologia.
- Só é possível agendar consulta para paciente e médico já cadastrados.
- Um médico não pode ter duas consultas no mesmo dia e horário.
- Ao remover um paciente ou médico, as consultas ligadas a ele também são removidas.

## Estrutura dos arquivos

| Arquivo | Função |
|---|---|
| `main.py` | Arquivo principal, com os menus. É ele que deve ser executado. |
| `pacientes.py` | Cadastro, atualização e remoção de pacientes |
| `medicos.py` | Cadastro, atualização e remoção de médicos |
| `consultas.py` | Agendamento e cancelamento de consultas |
| `relatorios.py` | Listagens e ranking |
| `dadoshospital.py` | Leitura e gravação do arquivo de dados |
| `dados.json` | Banco de dados do programa (já vem com um exemplo) |

## Como os dados são guardados

Tudo fica no `dados.json`, dividido em três listas:

```json
{
    "pacientes": [{"nome": "...", "cpf": "...", "nascimento": "...", "telefone": "...", "tipo_sanguineo": "..."}],
    "medicos":   [{"nome": "...", "crm": "...", "especialidade": "..."}],
    "consultas": [{"id": 1, "cpf": "...", "crm": "...", "data": "...", "hora": "..."}]
}
```

A consulta liga um paciente a um médico pelo CPF e pelo CRM. Se o `dados.json` for apagado, o programa cria um novo arquivo vazio na próxima execução.

## Exemplo de uso

1. Abra o programa e vá em **1 - Pacientes** → **1 - Cadastrar**.
2. Volte e vá em **2 - Médicos** → **1 - Cadastrar**.
3. Vá em **3 - Consultas** → **1 - Agendar** e informe o CPF, o CRM, a data e a hora.
4. Em **4 - Relatórios**, veja as consultas agendadas e o ranking de médicos.
5. Use **0 - Salvar e Sair** para encerrar.
