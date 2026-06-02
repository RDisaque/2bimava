#larissa: (lógica matematica)
def calcular_imc(p, a):
   imc = p / (a ** 2)
   return round(imc, 2)
#Beatriz: (Classificação de dados)
def verificador(imc):
   if imc >=25:
      return "ACIMA DO PESO!"
   else:
      return "NORMAL"
#Isaque: (Especialista em Conteúdo)
def gerar_aviso(status):
   if status == "ACIMA DO PESO!":
      return "Considere buscar orientação de um profissional de saúde para receber recomendações adequadas."
   else:
      return "Excelente! Seu IMC está na faixa saudável, continue assim."
#Isaque: (Engenheiro de Integração)
peso = float(input("Digite seu peso: ").replace(",", "."))
altura = float(input("Digite sua altura: ").replace(",", "."))
imc = calcular_imc(peso, altura)
status_final = verificador(imc)
mensagem = gerar_aviso(status_final)
print(f"\nIMC: {imc}")
print(f"Status: {status_final}")
print(f"Mensagem: {mensagem}")