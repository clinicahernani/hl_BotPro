import requests

# ==========================================================
# CONFIGURAÇÃO DE TESTE
EMAIL = "hernaniloth@gmail.com"
SENHA = "Shadowskull05449598" 
# ==========================================================

def testar_login():
    url_login = "https://auth.iqoption.com/api/v2/login"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
        "Content-Type": "application/x-www-form-urlencoded"
    }
    
    payload = {
        "email": EMAIL,
        "password": SENHA
    }

    print(f"🚀 Iniciando teste de conexão para: {EMAIL}...")
    print(f"DEBUG - Email enviado: '{EMAIL}'")
    print(f"DEBUG - Senha enviada: '{SENHA}'")
    
    try:
        # Usando requests.post diretamente para evitar o erro de 'function object'
        response = requests.post(url_login, data=payload, headers=headers, verify=False)
        
        print(f"📡 Status Code: {response.status_code}")
        
        if response.status_code == 200:
            print("✅ SUCESSO! O servidor aceitou as credenciais.")
            print(f"🔑 Token recebido: {response.cookies.get('ssid')[:10]}...")
        elif response.status_code == 401:
            print("❌ ERRO 401: A IQ Option rejeitou este Email ou Senha.")
            print("DICA: Tente mudar a senha no site para algo como 'Teste123' e tente aqui.")
        else:
            print(f"❓ Resposta do servidor: {response.text}")

    except Exception as e:
        print(f"💥 Erro técnico: {e}")

if __name__ == "__main__":
    testar_login()