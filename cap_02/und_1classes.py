import math
import numpy as np
import matplotlib.pyplot as plt
import cmath
from abc import ABC, abstractmethod

class unidade1(ABC):
    c = 3 * 1e8
    e0 = 8.854e-12
    mu0 = 4 * math.pi * 1e-7
    

    @abstractmethod
    def calcular_parametros(self):
        pass

class tangente_de_perdas:
    def __init__(self, sig, er1, er2, f):
        self.sig = sig
        self.er1 = er1
        self.er2 = er2
        self.f = f
        self.e0 = 8.854e-12

    def calcular_parametros(self):
        w = 2 * math.pi * self.f
        e1 = self.e0 * self.er1
        e2 = self.e0 * self.er2
        tan = (self.sig + w * e2) / (w * e1)
        e = e1 * (1 + 1j * tan)


        
        f_array = np.logspace(2, 12, 500)
        w_array = 2 * np.pi * f_array
        tan_array = (self.sig + w_array * e2) / (w_array * e1)

        plt.figure(figsize=(8,5))
        plt.semilogx(f_array, tan_array)
        plt.xlabel("Frequência (Hz)")
        plt.ylabel("Tangente de perdas")
        plt.grid(True)
        plt.show()

        return {"Tangente de perdas": tan, "Permissividade elétrica": e}

class parametros_distribuidos(unidade1):

    def pedir_param(self, nome, mensagem):
        
        if nome not in self.parametros:
            self.parametros[nome] = float(input(mensagem))
        return self.parametros[nome]
    def pedir_float(mensagem):
        while True:
            try:
                return float(input(mensagem))
            except ValueError:
                print("Insira um valor válido!")

    def coaxial_R(self):
        a_mm = self.pedir_param("a", "Entre com raio interno a (mm): ")
        a = a_mm/1000
        b_mm = self.pedir_param("b", "Entre com raio externo b (mm): ")
        b = b_mm/1000
        f = self.pedir_param("f", "Entre com frequência f (Hz): ")
        mur = self.pedir_param("mur", "Entre com permeabilidade relativa μr: ")
        sigma_c = self.pedir_param("sigma_c", "Entre com condutividade do condutor σc (S/m): ")

        mu = mur * self.mu0
        return (1/(2*math.pi))*(1/a + 1/b)*math.sqrt((math.pi*f*mu)/(sigma_c))

    def coaxial_L(self):
        a_mm = self.pedir_param("a", "Entre com raio interno a (mm): ")
        a = a_mm/1000
        b_mm = self.pedir_param("b", "Entre com raio externo b (mm): ")
        b = b_mm/1000
        mur = self.pedir_param("mur", "Entre com permeabilidade relativa μr: ")

        mu = mur * self.mu0
        return mu/(2*math.pi)*math.log(b/a)

    def coaxial_G(self):
        a_mm = self.pedir_param("a", "Entre com raio interno a (mm): ")
        a = a_mm/1000
        b_mm = self.pedir_param("b", "Entre com raio externo b (mm): ")
        b = b_mm/1000
        sigma_d = self.pedir_param("sigma_d", "Entre com condutividade dielétrica σd (S/m): ")

        return (2*math.pi*sigma_d)/(math.log(b/a))

    def coaxial_C(self):
        a_mm = self.pedir_param("a", "Entre com raio interno a (mm): ")
        a = a_mm/1000
        b_mm = self.pedir_param("b", "Entre com raio externo b (mm): ")
        b = b_mm/1000
        er = self.pedir_param("er", "Entre com permissividade relativa εr: ")

        epsilon = er * self.e0
        return (2*math.pi*epsilon)/(math.log(b/a))
    
    def bifilar_R(self):
        a_mm = self.pedir_param("a", "Entre com raio do condutor a (mm): ")
        a = a_mm/1000
        f = self.pedir_param("f", "Entre com frequência f (Hz): ")
        mur = self.pedir_param("mur", "Entre com permeabilidade relativa μr: ")
        sigma_c = self.pedir_param("sigma_c", "Entre com condutividade do condutor σc (S/m): ")

        mu = mur * self.mu0
        return (1/a)*math.sqrt(f*mu/sigma_c)

    def bifilar_L(self):
        a_mm = self.pedir_param("a", "Entre com raio do condutor a (mm): ")
        a = a_mm/1000
        d_mm = self.pedir_param("d", "Entre com distância entre centros d (mm): ")
        d = d_mm/1000
        mur = self.pedir_param("mur", "Entre com permeabilidade relativa μr: ")

        mu = mur * self.mu0
        return (mu/math.pi)*np.arccosh(d/(2*a))

    def bifilar_G(self):
        a_mm = self.pedir_param("a", "Entre com raio do condutor a (mm): ")
        a = a_mm/1000
        d_mm = self.pedir_param("d", "Entre com distância entre centros d (mm): ")
        d = d_mm/1000
        sigma_d = self.pedir_param("sigma_d", "Entre com condutividade dielétrica σd (S/m): ")

        return (math.pi*sigma_d)/(np.arccosh(d/(2*a)))

    def bifilar_C(self):
        a_mm = self.pedir_param("a", "Entre com raio do condutor a (mm): ")
        a = a_mm/1000
        d_mm = self.pedir_param("d", "Entre com distância entre centros d (mm): ")
        d = d_mm/1000
        er = self.pedir_param("er", "Entre com permissividade relativa εr: ")

        epsilon = er * self.e0
        return (math.pi*epsilon)/(np.arccosh(d/(2*a)))
    def calcular_parametros(self):
        
        pass

class caracteristicas_lt(unidade1):

    def pedir_param(self, nome, mensagem):
        
        if nome not in self.parametros:
            self.parametros[nome] = float(input(mensagem))
        return self.parametros[nome]
    
    def geral_cp(self):
        r = self.pedir_param("r", "Insira a resistência por metro (Ohm/m): ")
        l = self.pedir_param("l", "Insira a indutância por metro (H/m): ")
        g = self.pedir_param("g","Insira a condutância por metro (S/m): ")
        c = self.pedir_param("c","insira a capacitância por metro (F/m): ")
        f = self.pedir_param("f", "Insira a frequência de operação (Hz): ")

        w = 2 * math.pi * f
        return(cmath.sqrt((r+1j*w*l)*(g+1j*w*c)))
    
    def geral_zc(self):
        r = self.pedir_param("r", "Insira a resistência por metro (Ohm/m): ")
        l = self.pedir_param("l", "Insira a indutância por metro (H/m): ")
        g = self.pedir_param("g","Insira a condutância por metro (S/m): ")
        c = self.pedir_param("c","insira a capacitância por metro (F/m): ")
        f = self.pedir_param("f", "Insira a frequência de operação (Hz): ")

        w = 2 * math.pi * f
        return(cmath.sqrt((r + 1j*w*l)/(g + 1j*w*c)))
    
    def semperdas_cp(self):
        l = self.pedir_param("l", "Insira a indutância por metro (H/m): ")
        c = self.pedir_param("c","insira a capacitância por metro (F/m): ")
        f = self.pedir_param("f", "Insira a frequência de operação (Hz): ")

        w = 2 * math.pi * f
        return(1j*w*cmath.sqrt(l*c))
    def semperdas_zc(self):
        l = self.pedir_param("l", "Insira a indutância por metro (H/m): ")
        c = self.pedir_param("c","insira a capacitância por metro (F/m): ")

        return(cmath.sqrt(l/c))
    def semdistorcao_cp(self):
        r = self.pedir_param("r", "Insira a resistência por metro (Ohm/m): ")
        l = self.pedir_param("l", "Insira a indutância por metro (H/m): ")
        g = self.pedir_param("g","Insira a condutância por metro (S/m): ")
        c = self.pedir_param("c","insira a capacitância por metro (F/m): ")
        f = self.pedir_param("f", "Insira a frequência de operação (Hz): ")

        w = 2 * math.pi * f
        return(cmath.sqrt(r*g)+1j*w*cmath.sqrt(l*c))
    def semdistorcao_zc(self):
        l = self.pedir_param("l", "Insira a indutância por metro (H/m): ")
        c = self.pedir_param("c","insira a capacitância por metro (F/m): ")
        return(cmath.sqrt(l/c))
    def coaxial_cp(self):
        r = self.pedir_param("r", "Insira a resistência por metro (Ohm/m): ")
        l = self.pedir_param("l", "Insira a indutância por metro (H/m): ")
        g = self.pedir_param("g","Insira a condutância por metro (S/m): ")
        c = self.pedir_param("c","insira a capacitância por metro (F/m): ")
        f = self.pedir_param("f", "Insira a frequência de operação (Hz): ")

        w = 2 * math.pi * f
        return(cmath.sqrt(r*g)+1j*w*cmath.sqrt(l*c))
    def coaxial_zc(self):
        er = self.pedir_param("er", "Insira a permissividade relativa: ")
        a_mm = self.pedir_param("a", "Insira o raio do condutor interior (mm): ")
        a = a_mm/1000
        b_mm = self.pedir_param("b", "Insira o raio do condutor externo (mm): ")
        b = b_mm/1000
        return(60/(cmath.sqrt(er))*cmath.log(b/a))

    def calcular_parametros(self):
        
        pass

class transmissao_de_potencia(unidade1):

    def pedir_param(self, nome, mensagem):
        if nome not in self.parametros:
            self.parametros[nome] = float(input(mensagem))
        return self.parametros[nome]

    def calcular_parametros(self):
        
        V0_plus = self.pedir_param("V0_plus", "Insira a amplitude de V0⁺ (V): ")
        Z0_real = self.pedir_param("Z0_real", "Insira a parte real de Z0 (Ohms): ")
        Z0_imag = self.pedir_param("Z0_imag", "Insira a parte imaginária de Z0 (Ohms): ")
        alpha = self.pedir_param("alpha", "Insira a constante de atenuação α (1/m): ")
        z_max = self.pedir_param("z_max", "Insira o comprimento máximo da linha (m): ")

        
        Z0 = complex(Z0_real, Z0_imag)
        Z0_abs = abs(Z0)
        theta = cmath.phase(Z0)

       
        z = np.linspace(0, z_max, 500)
        Pz = 0.5 * (V0_plus**2 / Z0_abs) * np.exp(-2 * alpha * z) * math.cos(theta)
        P_med = V0_plus**2/(2*Z0_abs)*np.exp(-2*alpha*z) 
        
        print(f"Potência média P(z) = {P_med} W")
        print(f"\nPotência inicial P⁺(0) = {Pz[0]} W")
        print(f"Ângulo de Z0 = {theta*180/math.pi:.2f} graus")
        print(f"|Z0| = {Z0_abs:.3f} Ohms\n")

        
        plt.figure(figsize=(8,4))
        plt.plot(z, Pz, label="P⁺(z)")
        plt.xlabel("Distância z (m)")
        plt.ylabel("Potência Ativa P⁺(z) [W]")
        plt.title("Potência transmitida ao longo da linha")
        plt.grid(True)
        plt.legend()
        plt.show()

        return Pz
    
class tensoes_e_impedancias(unidade1):

    def pedir_param(self, nome, mensagem):
        if nome not in self.parametros:
            entrada = input(mensagem)
            try:
                
                self.parametros[nome] = float(entrada)
            except ValueError:
                try:
                    
                    self.parametros[nome] = complex(entrada.replace("i", "j"))
                except ValueError:
                    print("Entrada inválida! Use número real ou complexo.")
                    return self.pedir_param(nome, mensagem)
        return self.parametros[nome]
    
    def coef_reflexao(self):
        zl = self.pedir_param("zl","Insira a impedância da carga (Ohms): ")
        z0 = self.pedir_param("z0","Insira  a impedância característica (Ohms): ")
        return((zl - z0)/(zl+z0))
    
    def impedancia_de_entrada(self):
        zl = self.pedir_param("zl","Insira a impedância da carga (Ohms): ")
        z0 = self.pedir_param("z0","Insira  a impedância característica (Ohms): ")
        l = self.pedir_param("l", "Insira o comprimento da linha (m): ")
        lamb = self.pedir_param("lamb", "Insira o comprimento de onda (m): ")

        beta = (2*math.pi)/lamb
        tg = math.tan(beta*l)

        return(z0*((zl-1j*z0*tg)/(z0-1j*zl*tg)))
    
    def tensao_de_entrada(self):
        zin = self.pedir_param("zin", "Insira a impedância de entrada (Ohms): ")
        zs = self.pedir_param("zs", "Insira a impedância da fonte (Ohms): ")
        vs =  self.pedir_param("vs", "Insira a tensão da fonte (V): ")

        return(zin/(zin + zs)*vs)
    
    def calcular_parametros(self):
        pass