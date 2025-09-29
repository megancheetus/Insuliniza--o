import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from PIL import Image, ImageTk
import os
import sys

# Function to find the path of resource files
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# Data structure for patient profiles
perfis_data = {
    "Perfil 1 (0,3 UI/kg)": {
        "descricao": "Pacientes nefropatas crônicos, desnutridos, muito sensíveis a insulina ou em alto risco de hipoglicemia.",
        "valor": 0.3
    },
    "Perfil 2 (0,4 UI/kg)": {
        "descricao": "Pacientes sem sobrepeso, com boa sensibilidade para insulinoterapia e risco baixo de hiperglicemia.",
        "valor": 0.4
    },
    "Perfil 3 (0,5 UI/kg)": {
        "descricao": "Para pacientes com sobrepeso, baixa resistência a insulina e sem outras comorbidades.",
        "valor": 0.5
    },
    "Perfil 4 (0,6 UI/kg)": {
        "descricao": "Pacientes internados de difícil controle glicêmico, com comorbidades como obesidade, em corticoterapia contínua e com resistência a insulina aumentada.",
        "valor": 0.6
    }
}

# Calculation Function
def calcular_doses():
    try:
        peso_str = entry_peso.get().replace(',', '.')
        if not peso_str:
             label_resultado.config(text="Erro: Por favor, digite o peso.")
             return
        
        peso = float(peso_str)
        perfil_selecionado = combo_perfil.get()

        if peso <= 0:
            label_resultado.config(text="Erro: O peso deve ser maior que zero.")
            return

        ui_kg = perfis_data[perfil_selecionado]["valor"]
        
        dose_diaria_total = peso * ui_kg
        nph_total = dose_diaria_total * 0.5
        regular_total = dose_diaria_total * 0.5
        regular_cafe = regular_total / 3
        regular_almoco = regular_total / 3
        regular_janta = regular_total / 3
        nph_diurna = (2/3) * nph_total
        nph_noturna = (1/3) * nph_total

        resultado_texto = (
            f"Dose Diária Total: {dose_diaria_total:.2f} UI\n\n"
            f"Regular (Café): {regular_cafe:.2f} UI\n"
            f"Regular (Almoço): {regular_almoco:.2f} UI\n"
            f"Regular (Jantar): {regular_janta:.2f} UI\n\n"
            f"NPH Diurna: {nph_diurna:.2f} UI\n"
            f"NPH Noturna: {nph_noturna:.2f} UI"
        )
        label_resultado.config(text=resultado_texto)

    except ValueError:
        label_resultado.config(text="Erro: Digite um valor numérico válido para o peso.")
    except KeyError:
        label_resultado.config(text="Erro: Selecione um perfil da lista.")

# --- GUI Creation ---
janela = ttk.Window(themename="litera")
janela.title("Calculadora de Insulinização")
janela.geometry("550x950")

try:
    caminho_icone = resource_path("meu_icone.ico") 
    janela.iconbitmap(caminho_icone)
except Exception:
    print("Ícone 'meu_icone.ico' não encontrado. Usando ícone padrão.")

# Banner
try:
    caminho_banner = resource_path("Unlimited.png")
    banner_original = Image.open(caminho_banner)
    banner_tk = ImageTk.PhotoImage(banner_original)
    label_banner = ttk.Label(janela, image=banner_tk)
    label_banner.pack(pady=20)
except Exception as e:
    print(f"Não foi possível carregar o banner: {e}")
    ttk.Label(janela, text="Calculadora de Insulinização", font=("Helvetica", 16, "bold")).pack(pady=20)

# Frame for input fields
frame_inputs = ttk.Frame(janela)
frame_inputs.pack(pady=10, padx=20, fill='x')

label_peso = ttk.Label(frame_inputs, text="1. Digite o peso do paciente (kg):")
label_peso.pack(fill='x', pady=(10, 5))
entry_peso = ttk.Entry(frame_inputs, font=("Helvetica", 12))
entry_peso.pack(fill='x', pady=5)

# Area with the description of the profiles
frame_info_perfis = ttk.Labelframe(frame_inputs, text="2. Leia e escolha o perfil do paciente abaixo", bootstyle=INFO)
frame_info_perfis.pack(fill='x', pady=(20, 10))

for nome_perfil, data in perfis_data.items():
    texto_perfil = f"{nome_perfil}:\n{data['descricao']}"
    label_descricao = ttk.Label(
        frame_info_perfis, text=texto_perfil,
        wraplength=480, justify=LEFT, padding=(10, 5)
    )
    label_descricao.pack(fill='x', anchor='w')

# Selection menu (profile dropdown)
combo_perfil = ttk.Combobox(frame_inputs, values=list(perfis_data.keys()), state="readonly", font=("Helvetica", 11))
combo_perfil.pack(fill='x', pady=10)
combo_perfil.set('Selecione o perfil aqui...')

# Button to Calculate
botao_calcular = ttk.Button(janela, text="Calcular Doses", command=calcular_doses, bootstyle=SUCCESS)
botao_calcular.pack(pady=25, padx=20, fill='x')

# Result area
label_resultado = ttk.Label(janela, text="", font=("Courier New", 12, "bold"), justify=CENTER)
label_resultado.pack(pady=10)

janela.mainloop()