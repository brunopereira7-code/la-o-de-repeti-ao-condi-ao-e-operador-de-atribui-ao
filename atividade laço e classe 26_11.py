import os 
from dataclasses import dataclass 

@dataclass

class Funcionario:
    nome:str
    data_de_admissao:int
    matricula:int
    endereco:str  
    def mostrar_resultado_funcionario(self):
        print(f"seu nome é {self.nome} ")
        print(f"a data de admissao é {self.data_de_admissao} ")
        print(f" sua matricula é {self.matricula} ")
        print(f"o endereço do funcionario é {self.endereco} ") 

@dataclass
class Cliente:
    nome:str
    data_de_nascimento:int
    endereco:str 

    def mostrar_resultado_cliente(self):
        print(f"Seu nome é{self.nome}")
        print(f"Sua data de nascimento é {self.data_de_nascimento}")
        print(f"Seu endereço é {self.endereco}")


lista_funcionario=[]
lista_cliente=[] 

#laço de repetiçao, laco de condiçao
#laço de repetiçao tambem usa break
#funçao continue pra q serve

next=3
print(f"voce tem {next} tentativa de cadastro")
# nome da variavel e sinal maior que > 0:

while next > 0:
    try:
        sim_ou_nao=input("voce deseja cadastrar um funcionario ou cliente? sim ou nao :").lower().strip()

        if sim_ou_nao == 'nao':
            break
        if sim_ou_nao=='sim':

            pergunta=input("É funcionario ou cliente?")
            if pergunta =='funcionario':

                funcionario=Funcionario(
                nome=input("Digite seu nome:"),
                data_de_admissao=int(input("Digite sua data de admissao:")),
                matricula=int(input("Digite sua matricula")),
                endereco=input("Digite seu endereço:")) 
                lista_funcionario.append(funcionario)
                funcionario.mostrar_resultado_funcionario() 

            elif pergunta =='cliente':
                cliente=Cliente(
                nome=input("digite seu nome:"),
                data_de_nascimento=int(input("Digite sua data")),
                endereco=input("Digite seu endereco:")
                ) 
                lista_cliente.append(cliente) 
                cliente.mostrar_resultado_cliente()
        
            else: 
                print("Opaçao invalida é funcionario ou cliente") 

        #logica do contador 
        print(f"restam {next-1} tentativas") 
        next -= 1 
        # sinal de -= operador de atribuiçao 


    except ValueError:
        print("dados incorreto veja o que se pede")
        print(f"restam {next-1} tentativas") 

if next ==0:
    print("\nsuas tentivas acabaram")




