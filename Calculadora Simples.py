# calculadora.py

sair = False  # Controla Saída
resultados = []  # Lista vazia para receber os resultados

while not sair:
    
    num1 = input('Digite um número ou "q" para sair:\n')
    if num1.lower() == 'q':  # Verifica possível saida
        sair = True  # Se ele digirtar Q sair = verdade
        print("Obrigado por usar a calculadora")
        continue  # Do contrário continua
    num1 = float(num1)
    print('\n')

    operacao = input('Escolha qual operação deseja realizar, "+", "-", "/" ou "*", ou "q" para sair:\n')
    print('\n')
    
    num2 = input('Digite um número ou "q" para sair:\n')
    if num2.lower() == 'q':
        sair = True
        print("Obrigado por usar a calculadora")
        continue
    num2 = float(num2)
    print('\n')        
    
    
    
    if operacao.lower() == 'q':
        sair = True
        print("Obrigado por usar a calculadora")
        continue
    elif operacao == '+':
        resultado = (num1 + num2)
        print(f"A soma de {num1} + {num2} = {num1 + num2:.2f}")
        resultados.append(f"{num1} {operacao} {num2} = {resultado:.2f}")
        
        print('\n')
        
    elif operacao == '-':
        resultado = (num1 - num2)
        print(f"A subtração de {num1} - {num2} = {num1 - num2:.2f}")
        resultados.append(f"{num1} {operacao} {num2} = {resultado:.2f}")
        
        print('\n')
        
    elif operacao == '/':
        if num2 != 0:
            resultado = (num1 / num2)
            print(f"A divisão de {num1} / {num2} = {num1 / num2:.2f}")
            resultados.append(f"{num1} {operacao} {num2} = {resultado:.2f}")
            
            print('\n')
            
        else:
            print("Número não pode ser dividido por 0")
            continue
            print('\n')
            
    elif operacao == "*":
        resultado = (num1 * num2)
        print(f"A multiplicação de {num1} * {num2} = {num1 * num2:.2f}")
        resultados.append(f"{num1} {operacao} {num2} = {resultado:.2f}")
        
        print('\n')
    else:
        print("Escolha um operador valido.")
        continue
        print('\n')
    
print('\n')  # separação visual entre operações    

print("Histórico de operações:")
for n in resultados:
    print(n)
