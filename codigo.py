# passo a passo

# passo1 - entrar no sistema da empresa - https://dlp.hashtagtreinamentos.com/python/intensivao/login
# abrir o navegador e copiar o link

# passo2 - fazer login
# passo3 - importar a base de dados
# passo4 - cadastrar 1 produto
# passo5 - repetir pra todos os produtos

# IMPORTANTE: SEMPRE COMECE UM CODIGO EM PORTUGUES, DPS EM PYTHON
# para duvidas (21) 96721-8715

# usaremos pyautogui -> fazer alterações com python
import pyautogui
import time
import pandas
pyautogui.PAUSE = 0.5 # pausa 0.5s em cada comando

pyautogui.press("win") # pressiona a tecla
pyautogui.write("chrome") # escreve na caixa de texto
time.sleep(3)
pyautogui.press("enter")
time.sleep(3)
# entrando no site, mas precisamos de um delay
# pois o chrome deve abrir antes de escrever o link
# OUUU, adicionar um pause
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
time.sleep(3)

# passo2 - fazer login Point(x=740, y=380)
pyautogui.click(x=740, y=380) # clicar no campo usuario
pyautogui.write("exemplo.qualquer@gmail.com") 
pyautogui.click(x=530, y=467)
pyautogui.write("exemplo1234") # inserindo no campo senha
# pode usar tab invez de click? pode, mas esses numeros sao muito mais legais
pyautogui.click(x=709, y=547) # botao login
time.sleep(3)

# passo3 - importar a base de dados
pandas.read_csv('produtos.csv') # lendo a base de dados
tabela = pandas.read_csv('produtos.csv')

# passo4 - cadastrar 1 produto
#pyautogui.click(x=491, y=259)

#codigo = 'MOLO000251'
#pyautogui.write(codigo)
#pyautogui.press("tab")

#marca = 'Logitech'
#pyautogui.write(marca)
#pyautogui.press("tab")

#tipo = 'Mouse'
#pyautogui.write(tipo)
#pyautogui.press("tab")

#categoria = '1'
#pyautogui.write(categoria)
#pyautogui.press("tab")

#preco_unitario = '25.95'
#pyautogui.write(preco_unitario)
#pyautogui.press("tab")

#custo = '6.50'
#pyautogui.write(custo)
#pyautogui.press("tab")

#obs = ''
#pyautogui.write(obs)
#pyautogui.press("tab")

#pyautogui.press("enter") # butao enviar
#time.sleep(3)

# passo5 - repetir pra todos os produtos
#primeiro vamos rolar a tela pra cima,



for linha in tabela.index: # para cada linha na tabela
    pyautogui.scroll(100000) # rolagem pra cima
    pyautogui.click(x=491, y=259)

    codigo = tabela.loc[linha, 'codigo']
    pyautogui.write(codigo)
    pyautogui.press("tab")

    marca = tabela.loc[linha, 'marca']
    pyautogui.write(marca)
    pyautogui.press("tab")

    tipo = tabela.loc[linha, 'tipo']    
    pyautogui.write(tipo)
    pyautogui.press("tab")

    categoria = str(tabela.loc[linha, 'categoria'])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    preco_unitario = str(tabela.loc[linha, 'preco_unitario'])
    pyautogui.write(preco_unitario)
    pyautogui.press("tab")

    custo = str(tabela.loc[linha, 'custo'])
    pyautogui.write(custo)
    pyautogui.press("tab")

    obs = tabela.loc[linha, 'obs']
    if pandas.notna(obs):
        pyautogui.write(str(obs))
    pyautogui.press("tab")

    pyautogui.press("enter") # butao enviar
    time.sleep(3)