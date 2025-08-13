import requests
import random

# A URL da sua rota de criação de pratos
URL_CRIAR_PRATO = "http://127.0.0.1:5000/criar"

def popular_banco_com_requests(quantidade):

    print(f"Iniciando a população do banco de dados com {quantidade} pratos aleatórios...")
    
    for i in range(quantidade):
        # Escolhe um nome de prato aleatoriamente da lista
        nome_prato = "Salmão Grelhado com Legumes"
        
        # O 'data' da requisição POST deve ser um dicionário
        # onde a chave é o atributo 'name' do input do seu formulário HTML.
        dados_do_formulario = {
            'nome_prato': nome_prato
        }
        
        try:
            # Envia a requisição POST
            response = requests.post(URL_CRIAR_PRATO, data=dados_do_formulario)
            
            # Verifica o status da resposta
            if response.status_code == 200:
                print(f"Prato 'Salmão Grelhado com Legumes' adicionado com sucesso. Status: {response.status_code}")
            else:
                print(f"Erro ao adicionar prato 'Salmão Grelhado com Legumes'. Status: {response.status_code}")
                
        except requests.exceptions.ConnectionError as e:
            print("Erro de conexão! Certifique-se de que o servidor Flask está rodando.")
            print(f"Detalhes do erro: {e}")
            break # Interrompe o loop em caso de erro de conexão
    
    print("\nProcesso de popularção finalizado.")

if __name__ == "__main__":
    # Define a quantidade de pratos aleatórios para adicionar
    NUMERO_DE_PRATOS = 1000 
    popular_banco_com_requests(NUMERO_DE_PRATOS)