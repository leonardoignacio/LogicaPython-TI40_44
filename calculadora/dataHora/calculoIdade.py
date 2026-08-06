from datetime import datetime
def calcularIdade(dtNasc):
    dtAtual = datetime.today()
    idade = (dtAtual.year - dtNasc.year) - ((dtAtual.month, dtAtual.day)<(dtNasc.month, dtNasc.day))
    return idade 

def diasVividos(dtNasc):
  dtAtual = datetime.today()
  return (dtAtual-dtNasc).days
