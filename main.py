import os
from tkinter import *
from tkinter import ttk, colorchooser, messagebox
from modules.pdf import PDF

def main():
    # configurations
    root = Tk()
    root.title("Tkinter Bingo  -   Keiner Mendoza")

    style = ttk.Style()
    style.configure(
        "Custom.TEntry",
        padding=(5, 5) 
    )

    style.configure('Primary.TButton', 
        background='#00b9ce',     
        font=('Arial', 12),
        padding=(20, 4),
        borderwidth=2,
        relief="solid"
    ) 

    vcmd_postive_max_999999 = (root.register(validate_number_max_999999), "%P") 
    vcmd_max_len_29 = (root.register(validate_max_len_29), "%P") 

    # build and bind
    mainframe = ttk.Frame(root, padding=(20, 20))
    mainframe.grid(column=0, row=0, sticky=(N, W, E, S))
    mainframe.columnconfigure(0, weight=1)
    mainframe.rowconfigure(0, weight=1)

    container = ttk.Frame(mainframe, padding=(20, 20))
    container.grid(column=0, row=0, columnspan=4, sticky=(W, E))

    ttk.Label(
        container,
        text="Criador de Cartelas de Bingo",
        font=("Arial", 28, "bold")
    ).pack(fill="x")


    # bingo title     
    title = StringVar()
    ttk.Label(mainframe, text="Texto do cabeçalho", font=("Arial", 12)).grid(column=0, row=1, sticky=W, pady=10)
    title_input = ttk.Entry(mainframe, width=29, style="Custom.TEntry", textvariable=title, validate="key", validatecommand=vcmd_max_len_29)
    title_input.grid(column=0, row=2, columnspan=4, sticky=(W, E))
    title_input.focus()

    # amount bingo cards
    card_count = StringVar(value="1")
    ttk.Label(mainframe, text="Quantidade de Cartelas", font=("Arial", 12)).grid(column=0, row=3, columnspan=2, sticky=W, pady=10)
    ttk.Entry(mainframe, width=5, style="Custom.TEntry", textvariable=card_count, validate="key", validatecommand=vcmd_postive_max_999999).grid(column=0, row=4, columnspan=2, sticky=(W, E))

    ## preview font color
    font_color = StringVar(value="#000000")
    container_font_color = ttk.Frame(mainframe)
    container_font_color.grid(column=2, row=3, sticky=W, pady=10, padx=10)
    ttk.Label(container_font_color, text="Cor da Fonte", font=("Arial", 10)).grid(column=0, row=0, padx=5)
    square_font_color = Frame(container_font_color, width=14, height=14, bg="#000000", borderwidth=1, relief="solid")
    square_font_color.grid(column=1, row=0)

    ## preview background color
    background_color = StringVar(value="#ffffff")
    container_background_color = ttk.Frame(mainframe)
    container_background_color.grid(column=3, row=3, sticky=W, pady=10, padx=10)
    ttk.Label(container_background_color, text="Cor do Fundo", font=("Arial", 10)).grid(column=0, row=0, padx=5)
    square_background_color = Frame(container_background_color, width=14, height=14, bg="#ffffff", borderwidth=1, relief="solid")
    square_background_color.grid(column=1, row=0)

    ttk.Button(mainframe, text="Modificar", command=lambda:color_picker(frame=square_font_color, variable=font_color)).grid(column=2, row=4)
    ttk.Button(mainframe, text="Modificar", command=lambda:color_picker(frame=square_background_color, variable=background_color)).grid(column=3, row=4)

    ## font family 
    ttk.Label(mainframe, text="Familia da Fonte", font=("Arial", 12)).grid(column=0, row=5, sticky=W, pady=20)

    font_family = StringVar(value="times")
    options_container = ttk.Frame(mainframe)
    options_container.grid(column=0, row=6, columnspan=4, sticky=(W, E))

    ttk.Radiobutton(options_container, text='Helvetica', variable=font_family, value='helvetica').grid(column=0, row=0, sticky=W, padx=10)
    ttk.Radiobutton(options_container, text='Times', variable=font_family, value='times').grid(column=1, row=0, sticky=W, padx=10)
    ttk.Radiobutton(options_container, text='Courier', variable=font_family, value='courier').grid(column=2, row=0, sticky=W, padx=10)

    ## main button
    primary_button = ttk.Button(mainframe, text="Gerar Bingo", command=lambda:create_bingo_cards_pdf(
        title=title,
        card_count=card_count,
        background_color=background_color,
        font_color=font_color,
        font_family=font_family), style='Primary.TButton')
    
    primary_button.grid(column=3, row=7, padx=10)
    primary_button.bind("<Return>", lambda e:create_bingo_cards_pdf(
        title=title,
        card_count=card_count,
        background_color=background_color,
        font_color=font_color,
        font_family=font_family))

    root.mainloop()

def create_bingo_cards_pdf(
    title,
    card_count,
    background_color,
    font_color,
    font_family
):
    """
    read all variables and call the method class for generate bingos pdf
    """
    title_value = title.get()
    if not title_value:
        messagebox.showerror(
            title="Cabeçalho não valido",
            message="Por favor, informe o titulo de seu bingo" 
        )
        return None

    card_count_value = card_count.get()
    if card_count_value == "":
        messagebox.showerror(
            title="A quantidade de cartelas fornecida não é válida",
            message="Por favor, informe quantas cartelas você deseja gerar" 
        )
        return None
    card_count_value = int(card_count_value)

    filename = PDF.print_all_cards(
        title_text=title_value,
        cards_count=card_count_value,    
        title_background_hexa=background_color.get(),
        title_color_hexa=font_color.get(),
        font_family=font_family.get(),
    )

    # if Windows
    if os.name == 'nt':  
        os.startfile(filename)
    else:  
        # if macOS o Linux
        os.system(f'xdg-open "{filename}"')

    messagebox.showinfo(
        title="Bingo gerado com sucesso",
        message="Seu bingo foi gerado com sucesso. Visita o site do criador deste programa em https://keinermendoza.com" 
    )
    

def validate_max_len_29(new_value)-> bool:
    return len(new_value) <= 29

def validate_number_max_999999(new_value) -> bool:
    # avoids extra validation if user cleans the field
    if new_value == "":
        return True
    elif new_value.isdigit():
        return int(new_value) <= 999999 
    return False

# https://www.youtube.com/watch?v=V_7qCKdr3CI&list=LL&index=4
def color_picker(frame: Frame, variable: StringVar):
    """
    updates color variable and changes square's background color for preview
    """
    _, color_code = colorchooser.askcolor(title="Escolha uma cor")
    if color_code:
        variable.set(color_code)
        frame.config(bg=color_code)

main()