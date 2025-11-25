import PySimpleGUI as sg
import pandas as pd


sg.theme("SystemDefault")

# -------------------------------
# Função auxiliar: carrega Excel
# -------------------------------
def carregar_excel(caminho):
    try:
        df = pd.read_excel(caminho)
        return df
    except Exception as e:
        sg.popup_error(f"Erro ao ler o arquivo:\n{e}")
        return None

# -------------------------------
# Layout da aplicação
# -------------------------------
layout = [
    [sg.Text("Arquivo Excel:"), sg.Input(key="-FILE-"), sg.FileBrowse("Escolher")],
    [sg.Button("Carregar"), sg.Button("Sair")],
    [sg.Text("Filtro:"), sg.Input(key="-FILTRO-", size=30)],
    [sg.Button("Aplicar Filtro")],
    [sg.Table(
        values=[[]],
        headings=[],
        key="-TABELA-",
        auto_size_columns=True,
        display_row_numbers=False,
        justification="left",
        num_rows=20,
        alternating_row_color="#f0f0f0"
    )],
    [sg.Button("Salvar Alterações no Excel", key="-SALVAR-", visible=False)]
]

window = sg.Window("Gerenciador de Excel", layout, finalize=True)

df = None
df_original = None

# -------------------------------
# Loop principal do programa
# -------------------------------
while True:
    event, values = window.read()

    if event in (sg.WIN_CLOSED, "Sair"):
        break

    # Carregar Excel
    if event == "Carregar":
        caminho = values["-FILE-"]

        if caminho == "":
            sg.popup_error("Selecione um arquivo primeiro.")
            continue

        df = carregar_excel(caminho)

        if df is not None:
            df_original = df.copy()
            window["-TABELA-"].update(values=df.values.tolist(), headings=list(df.columns))
            window["-SALVAR-"].update(visible=True)
            sg.popup("Arquivo carregado com sucesso!")

    # Aplicar filtro
    if event == "Aplicar Filtro" and df is not None:
        texto = values["-FILTRO-"]

        if texto.strip() == "":
            df_filtrado = df_original
        else:
            df_filtrado = df_original[df_original.apply(lambda row: row.astype(str).str.contains(texto, case=False).any(), axis=1)]

        df = df_filtrado
        window["-TABELA-"].update(values=df.values.tolist())

    # Salvar alterações
    if event == "-SALVAR-" and df is not None:
        caminho = values["-FILE-"]
        try:
            df.to_excel(caminho, index=False)
            sg.popup("Alterações salvas com sucesso!")
        except Exception as e:
            sg.popup_error(f"Erro ao salvar o arquivo:\n{e}")

window.close()
import PySimpleGUI as sg
import pandas as pd

sg.theme("SystemDefault")

# -------------------------------
# Função auxiliar: carrega Excel
# -------------------------------
def carregar_excel(caminho):
    try:
        df = pd.read_excel(caminho)
        return df
    except Exception as e:
        sg.popup_error(f"Erro ao ler o arquivo:\n{e}")
        return None

# -------------------------------
# Layout da aplicação
# -------------------------------
layout = [
    [sg.Text("Arquivo Excel:"), sg.Input(key="-FILE-"), sg.FileBrowse("Escolher")],
    [sg.Button("Carregar"), sg.Button("Sair")],
    [sg.Text("Filtro:"), sg.Input(key="-FILTRO-", size=30)],
    [sg.Button("Aplicar Filtro")],
    [sg.Table(
        values=[[]],
        headings=[],
        key="-TABELA-",
        auto_size_columns=True,
        display_row_numbers=False,
        justification="left",
        num_rows=20,
        alternating_row_color="#f0f0f0"
    )],
    [sg.Button("Salvar Alterações no Excel", key="-SALVAR-", visible=False)]
]

window = sg.Window("Gerenciador de Excel", layout, finalize=True)

df = None
df_original = None

# -------------------------------
# Loop principal do programa
# -------------------------------
while True:
    event, values = window.read()

    if event in (sg.WIN_CLOSED, "Sair"):
        break

    # Carregar Excel
    if event == "Carregar":
        caminho = values["-FILE-"]

        if caminho == "":
            sg.popup_error("Selecione um arquivo primeiro.")
            continue

        df = carregar_excel(caminho)

        if df is not None:
            df_original = df.copy()
            window["-TABELA-"].update(values=df.values.tolist(), headings=list(df.columns))
            window["-SALVAR-"].update(visible=True)
            sg.popup("Arquivo carregado com sucesso!")

    # Aplicar filtro
    if event == "Aplicar Filtro" and df is not None:
        texto = values["-FILTRO-"]

        if texto.strip() == "":
            df_filtrado = df_original
        else:
            df_filtrado = df_original[df_original.apply(lambda row: row.astype(str).str.contains(texto, case=False).any(), axis=1)]

        df = df_filtrado
        window["-TABELA-"].update(values=df.values.tolist())

    # Salvar alterações
    if event == "-SALVAR-" and df is not None:
        caminho = values["-FILE-"]
        try:
            df.to_excel(caminho, index=False)
            sg.popup("Alterações salvas com sucesso!")
        except Exception as e:
            sg.popup_error(f"Erro ao salvar o arquivo:\n{e}")

window.close()
