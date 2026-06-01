#larissa: (lógica matematica)
def calcular_imc(p, a)
   icm = p/(a ** 2)
   return icm
#Beatriz: Classificação de dados
def verificadoR (icm):
   if icm >=25:
      return "Você está acima do peso!"
   else:
      return "Você está saudavel!"