from und_1classes import tangente_de_perdas, parametros_distribuidos, caracteristicas_lt, transmissao_de_potencia, tensoes_e_impedancias

#Verificação de número (evitar número com vírgula e i como número complexo)
def pedir_float(mensagem):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print("Insira um valor válido!")

def main():

    
    print("\t\t=== Calculadora para a primeira unidade de Linhas e Transmissão de Ondas===\n")
    while True:
        print("\tEscolha a operação:")
        print("\t(1)\tCalcular e plotar o gráfico da tangente de perdas:")
        print("\t(2)\tCalcular os parâmetros distribuidos:")
        print("\t(3)\tConstante de propagação & Impedância característica:")
        print("\t(4)\tTransmissão de Potência:")
        print("\t(5)\t Coeficiente de reflexão, Tensões & Impedâncias")
        print("\t(0)\tEncerrar o programa:\n")
        opcao = input("\tEscolha (1/2/3/4/5/0): ").strip()

        match opcao:

            case '1':

                material = input("Insira o nome do material: \n")
                sig = pedir_float(f"Insira a condutividade do {material}: \n")
                er1 = pedir_float(f"Insira a permissividade real do {material}: \n")
                er2 = pedir_float(f"Insira a permissividade imaginária do {material}: \n")
                f = pedir_float(f"Frequência inicial de operação (Hz): \n")

                parametros = tangente_de_perdas(sig, er1, er2, f)
                resultado = parametros.calcular_parametros()

                print("\n=== Parâmetros ===")
                for param, valor in resultado.items():
                    print(f"{param}: {valor}")
                print("\n")
            
            case '2':

                dist = parametros_distribuidos()
                

                while True:
                    print("\n=== Parâmetros distribuídos ===")
                    print("Escolha o tipo de linha:")
                    print("(1)\tCabos coaxiais")
                    print("(2)\tLinha bifilar")
                    print("(0)\tVoltar")
                    tipo = input("Escolha (1/2/0): ").strip()

                    if tipo == '0':
                        break

                    dist.parametros = {}

                    while True:
                        print("\nEscolha o parâmetro a calcular:")
                        print("(R)\tResistência por unidade de comprimento")
                        print("(L)\tIndutância por unidade de comprimento")
                        print("(G)\tCondutância por unidade de comprimento")
                        print("(C)\tCapacitância por unidade de comprimento")
                        print("(0)\tVoltar")
                        parametro = input("Escolha (R/L/G/C): ").strip().upper()

                        if parametro == '0':
                            break
                        
                        if tipo == '1':  
                            if parametro == 'R':
                                print(f"\nR = {dist.coaxial_R()} Ohm/m\n")
                            elif parametro == 'L':
                                print(f"\nL = {dist.coaxial_L()} H/m\n")
                            elif parametro == 'G':
                                print(f"\nG = {dist.coaxial_G()} S/m\n")
                            elif parametro == 'C':
                                print(f"\nC = {dist.coaxial_C()} F/m\n")

                        elif tipo == '2':  
                            if parametro == 'R':
                                print(f"\nR = {dist.bifilar_R()} Ohm/m\n")
                            elif parametro == 'L':
                                print(f"\nL = {dist.bifilar_L()} H/m\n")
                            elif parametro == 'G':
                                print(f"\nG = {dist.bifilar_G()} S/m\n")
                            elif parametro == 'C':
                                print(f"\nC = {dist.bifilar_C()} F/m\n")


            case '3':
                dist = caracteristicas_lt()
                #dist.parametros = {}
                while True:
                    dist.parametros = {}
                    print("Insira o caso:")
                    print("(1)\tGeral\n(2)\tSem Perdas\n(3)\tSem distorção\n(4)\tCabo coaxial com dielétrico não magnético\n(0)\tVoltar")
                    caso = input("Escolha (1/2/3/4/0): ").strip()

                    if caso == '0':
                        break

                    while True:
                        print("Escolha a característica a calcular:")
                        print("(1)\tConstante de propagação")
                        print("(2)\tImpedância característica")
                        print("(0)\tVoltar")
                        caracteristica = input("Escolha (1/2/0): ").strip()

                        if caracteristica == '0':
                            break

                        if caso == '1':
                            
                            if caracteristica == '1':
                                y = dist.geral_cp()
                                print(f"\nConstante de propagação = {y}\n")
                            elif caracteristica == '2':
                                zc = dist.geral_zc()
                                print(f"Impedância característica Zc = {zc} Ohm")
                            
                        if caso == '2':
                            
                            if caracteristica == '1':
                                y = dist.semperdas_cp()
                                print(f"\nConstante de propagação = {y}\n")
                            elif caracteristica == '2':
                                zc = dist.semperdas_zc()
                                print(f"Impedância característica Zc = {zc} Ohm")
                        
                        if caso == '3':
                            
                            if caracteristica == '1':
                                y = dist.semdistorcao_cp()
                                print(f"\nConstante de propagação = {y}\n")
                            elif caracteristica == '2':
                                zc = dist.semdistorcao_zc()
                                print(f"Impedância característica Zc = {zc} Ohm")

                        if caso == '4':
                            
                            if caracteristica == '1':
                                y = dist.coaxial_cp()
                                print(f"\nConstante de propagação = {y}\n")
                            elif caracteristica == '2':
                                zc = dist.coaxial_zc()
                                print(f"Impedância característica Zc = {zc} Ohm")



            case '4':

                print("Transmissão de potência\n")
                dist = transmissao_de_potencia()
                dist.parametros = {}
                pz = dist.calcular_parametros()

            case '5':
                dist = tensoes_e_impedancias()
                dist.parametros = {}

                while True:
                    #dist.parametros = {}
                    print("Escolha a ação:")
                    print("(1)\tCoeficiente de reflexão\n(2)\tImpedância de entrada\n(3)\tTensão de entrada\n(0)\tVoltar")
                    caso = input("Escolha (1/2/3/0): ").strip()

                    if caso == '0':
                        break

                    elif caso == '1':
                        t = dist.coef_reflexao()
                        print(f"\nCoeficiente de reflexão = {t}\n")

                    elif caso == '2':
                        zin = dist.impedancia_de_entrada()
                        print(f"Impedância de entrada = {zin} Ohm\n")
                    elif caso == '3':
                        vin = dist.tensao_de_entrada()
                        print(f"Tensão de entrada = {vin} V")

            case '0':

                print("Encerrando")
                break

            case _:
                
                print("Opção inválida! \n")




if __name__ == "__main__":
    main()