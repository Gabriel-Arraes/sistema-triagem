from binary_tree import BinaryTree
from patient import Patient

def register_patient(tree):
    print("\n --RECEPÇÃO-- ")
    cpf = input("CPF: ").strip()
    
    if tree.search(cpf) is not None:
        print("Erro: já existe um paciente cadastrado com este CPF.")
        return
    
    name = input("Nome Completo: ").strip()
    age = int(input("Idade: "))
    phone = input("Telefone: ").strip()
    
    
    new_patient = Patient(cpf, name, age, phone)
    tree.insert(new_patient)
    print(f"Paciente {name} cadastrado com sucesso")

def pre_consultation(tree):
    print("\n --PRÉ-CONSULTA (TRIAGEM)-- ")
    cpf = input("CPF do paciente: ").strip()
    
    patient = tree.search(cpf)
    
    if patient is None:
        print("Erro: paciente não encontrado.")
        return
    
    print(f"Paciente encontrado: {patient.name}, Idade: {patient.age}, Telefone: {patient.phone}") 
    
    print(f"Atendendo: {patient.name}")
    patient.weight = float(input("Peso (kg): "))
    patient.height = float(input("Altura (m): "))
    patient.bloodPressure = input("Pressão Arterial (ex: 120/80): ").strip()
    patient.temperature = float(input("Temperatura (°C): "))
    patient.symptoms = input("Sintomas: ").strip()
    
    print("Triagem registrada com sucesso")
    
    
def medical_consultation(tree):
    print("\n --CONSULTA MÉDICA-- ")
    cpf = input("CPF do paciente: ").strip()
        
    patient = tree.search(cpf)
        
    if patient is None:
        print("Erro: paciente não encontrado.")
        return
        
    print(f"Paciente encontrado: {patient.name}, Idade: {patient.age}, Telefone: {patient.phone}, Peso: {patient.weight}kg, Altura: {patient.height}m, Pressão Arterial: {patient.bloodPressure}, Temperatura: {patient.temperature}°C, Sintomas: {patient.symptoms}")
    print(f"Atendendo: {patient.name}")
    patient.diagnosis = input("Diagnóstico: ").strip()
    patient.prescription = input("Prescrição Médica: ").strip()
        
    print("Consulta médica registrada com sucesso")
        
def view_patient(tree):
    print("\n --CONSULTAR PRONTUÁRIO-- ")
    cpf = input("CPF do paciente: ").strip()            
    patient = tree.search(cpf)
            
    if patient is None:
        print("Erro: paciente não encontrado.")
        return
            
            
    print(f"Cadastro:{patient.name}, {patient.age}, {patient.phone}")
    print(f"Triagem: {patient.weight}kg, {patient.height}m, {patient.bloodPressure}, {patient.temperature}°C, {patient.symptoms}")
    print(f"Consulta Médica: {patient.diagnosis}, {patient.prescription}")

def discharge_patient(tree):
    print("\n --DAR ALTA-- ")
    cpf = input("CPF do paciente: ").strip()
    
    patient = tree.search(cpf)
    
    if patient is None:
        print("Erro: paciente não encontrado.")
        return
    
    tree.remove(cpf)
    print(f"Paciente {patient.name} removido do sistema com sucesso")




def main():
    tree = BinaryTree()
    
    while True:
        print("\n--- MENU ---")
        print("1. Cadastrar Paciente")
        print("2. Pré-Consulta (Triagem)")
        print("3. Consulta Médica")
        print("4. Consultar Prontuário")
        print("5. Dar Alta (Remover Paciente)")
        print("6. Sair")
        option = input("Escolha uma opção: ").strip()
        
        if option == "1":
            register_patient(tree)
        elif option == "2":
            pre_consultation(tree)
        elif option == "3":
            medical_consultation(tree)
        elif option == "4":
            view_patient(tree)
        elif option  == "5":
            discharge_patient(tree)
        elif option == "6":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.")
            
if __name__ == "__main__":
    main()