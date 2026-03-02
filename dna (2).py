# Felby01 | 01/03/26

import os

# Funcao que permite limpar o terminal;
def clean():
    os.system( "cls" if os.name == "nt" else "clear")

 # Funcao principal do programa;

def main():                          
    
    # Limpa o terminal;
    
    clean()

    # Visual e estilo
    y = " " * 22
    x = "-" * 55
    
    print(f'{y}DNA MATCHER{y}')
    print(x)

    # Coleta os valores para a fita de DNA;
    fita =  input("Fita de DNA: ").lower()      
    print()
    # Coleta os valores para o primer;
    primer =  input("Primer de DNA: ").lower()     
    
    print(x)
    
    # Inverte o primer para comparacao e remove o '5' e o '3';
    primer_invertido = primer[::-1].strip('53')  
                                                    

    # liga correntamente cada nucleotideos com o seu respectivo par;
    verificador = ''                  
    
    # Ajuda o .find() a 'andar';
    contador = 0                      
    
    # converte corretamente os nucleotideos para facilitar a comparacao;
     
    for letra in primer_invertido:   
    
    # 'dicionario';
    
        if letra == 'a':
            verificador += 't'
        elif letra == 't':
            verificador += 'a'
        elif letra == 'c':
            verificador += 'g'
        elif letra == 'g':
            verificador += 'c'
        
    # um laco para percorrer toda a fita de DNA;
    for i in range(len(fita)):       
        
        # verifica se tem ou nao ligacoes;
        buscador = fita.find(verificador, contador)
        
        # se tiver o programa informa onde tem;
        if buscador != -1:
            print(f'Ligacao na posicao {buscador}')
            # garante que o .find() busque na proxima posicao;
            contador = buscador + 1
        
        # se nao tiver, o programa diz que nao tem e encerra;
        if contador == 0:
            print('Nenhuma ligacao')
            break


# chama a main.        
main()

# :D

# Testes feitos:

    # print(len(primer) - 2)
    # print(fita)
    # print(primer_invertido[1])  
    # print(primer_invertido.strip('53'))
    # buscador = fita.find(verificador)