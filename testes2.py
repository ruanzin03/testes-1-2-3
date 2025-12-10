chamado = {
    "equipamento": "serviço principal",
    "tempo_parado_horas":5,
    "setor": "finançeiro",
    "status": "aberto",
}

if chamado ["equipamento"] == "servidor principal" or chamado ["tempo_parado_horas"] > 4:
   print(f"prioridade p1 - critica:",chamado["equipamento"])

elif chamado ["setor"] == "financeiro" and chamado ["tempo_parado_horas"] > 1:
     print(f"prioridades p2 - alta:", chamado["equipamento"])

else:
     print("prioridades p3 - normal")