from mimetypes import guess_type

login_salvo = "admin_ti"
senha_salva = "Sistemas@123"

login = input("Digite seu Login")
senha = input("Digite sua Senha")

if  login_salvo == login and senha_salva == senha:
    print("Acesso Concedido. Bem vindo ao Painel de Controle")

elif login_salvo == "guest" or senha_salva == "123456":
    print("Acesse Negado: Credenciais de Baixo risco ou Padrão de Segurança")
else:
    print("erro de acesso: Login ou Senhas invalidas")
