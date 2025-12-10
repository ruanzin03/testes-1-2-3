softwares_criticos = ["ERP", "Banco de Dados SQL", "Firewall"]

software_novo = input("Digite p software novo para ser instalado:")

if software_novo in softwares_criticos:
    print("atenção: Este software é critico e já está instalado. Nenhuma alteração é necessária.")
else:
    print("A instalação será iniciada!")
    softwares_criticos.append(software_novo)


    print(f"Lista de softwares já instalados e em processo de instalação:", softwares_criticos)