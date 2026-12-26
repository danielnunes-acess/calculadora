import ast
import customtkinter as ctk
from datetime import datetime
import pyperclip

APP_VERSION = "1.0.0"

# Configurações globais de aparência
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class CalculadoraFinanceira(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title(f"Calculadora Financeira v{APP_VERSION}")
        self.geometry("420x650")
        self.resizable(False, False)

        # Header / Título
        self.header_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.header_frame.pack(pady=(15, 10))

        self.title_label = ctk.CTkLabel(
            self.header_frame, 
            text=f"CALCULADORA FINANCEIRA  •  v{APP_VERSION}", 
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#4A90E2"
        )
        self.title_label.pack()

        # Tabview (Abas)
        self.tabview = ctk.CTkTabview(self, width=380, height=520)
        self.tabview.pack(padx=10, pady=5)

        # Criando as abas
        self.tab_calc = self.tabview.add("Calculadora")
        self.tab_desc = self.tabview.add("Descontos")
        self.tab_multa = self.tabview.add("Multa")
        self.tab_diario = self.tabview.add("Uso Diário")
        self.tab_parc = self.tabview.add("Parcelamento")

        # Inicializando cada aba
        self.setup_calculadora()
        self.setup_descontos()
        self.setup_multa()
        self.setup_uso_diario()
        self.setup_parcelamento()

        # Vincula o evento de teclado globalmente
        self.bind("<Key>", self.on_key_press)

        # Rodapé
        self.footer = ctk.CTkLabel(self, text=f"Calculadora Financeira · v{APP_VERSION}", font=ctk.CTkFont(size=10), text_color="gray")
        self.footer.pack(side="bottom", pady=5)

    def on_key_press(self, event):
        # Garante que o atalho só funcione se a aba da calculadora estiver visível
        if self.tabview.get() != "Calculadora":
            return

        char = event.char
        keysym = event.keysym

        if char in '0123456789.+-*/':
            if char == '/':
                self.on_calc_btn('÷')
            else:
                self.on_calc_btn(char)
        elif keysym in ('Return', 'KP_Enter'):
            self.on_calc_btn('=')
        elif keysym == 'BackSpace':
            self.on_calc_btn('⌫')
        elif keysym in ('Escape', 'Delete'):
            self.on_calc_btn('C')

    # ---------------------------------------------------------
    # ABA 1: CALCULADORA COMUM
    # ---------------------------------------------------------
    def setup_calculadora(self):
        self.calc_expr = ""
        self.ultima_operacao = ""
        self.ultimo_resultado = "0"
        self.historico = []
        
        self.calc_display_expr = ctk.CTkLabel(self.tab_calc, text="", font=ctk.CTkFont(size=14), text_color="gray", anchor="e")
        self.calc_display_expr.pack(fill="x", padx=15, pady=(5, 0))

        self.calc_display = ctk.CTkLabel(self.tab_calc, text="0", font=ctk.CTkFont(size=36, weight="bold"), anchor="e")
        self.calc_display.pack(fill="x", padx=15, pady=(0, 15))

        buttons = [
            ['C', '÷', '*', '⌫'],
            ['7', '8', '9', '-'],
            ['4', '5', '6', '+'],
            ['1', '2', '3', '='],
            ['0', '.', '+/-', '']
        ]

        grid_frame = ctk.CTkFrame(self.tab_calc, fg_color="transparent")
        grid_frame.pack()

        for r, row in enumerate(buttons):
            for c, char in enumerate(row):
                if not char:
                    continue
                color = "#E65100" if char == 'C' else ("#FF9800" if char in ['÷', '*', '-', '+'] else ("#0288D1" if char == '=' else "#333333"))
                btn = ctk.CTkButton(
                    grid_frame, text=char, width=75, height=50, 
                    font=ctk.CTkFont(size=18, weight="bold"),
                    fg_color=color, hover_color="#555555" if color == "#333333" else None,
                    command=lambda ch=char: self.on_calc_btn(ch)
                )
                btn.grid(row=r, column=c, padx=4, pady=4)

        ctk.CTkButton(
            self.tab_calc,
            text="📜 Histórico",
            width=300,
            command=self.mostrar_historico
        ).pack(pady=(12, 5))

    def on_calc_btn(self, char):
        operadores = ['+', '-', '*', '÷']

        if char == 'C':
            self.calc_expr = ""
            self.calc_display.configure(text="0")
            self.calc_display_expr.configure(text="")

        elif char == '⌫':
            self.calc_expr = self.calc_expr[:-1]
            self.calc_display.configure(
                text=self.calc_expr if self.calc_expr else "0"
            )

        elif char == '=':
            if not self.calc_expr:
                return

            expressao_original = self.calc_expr

            while self.calc_expr and self.calc_expr[-1] in operadores:
                self.calc_expr = self.calc_expr[:-1]

            if not self.calc_expr:
                self.calc_expr = expressao_original
                return

            try:
                expr_to_eval = self.calc_expr.replace('÷', '/')
                res = self.avaliar_expressao_segura(expr_to_eval)

                if isinstance(res, float) and res.is_integer():
                    res = int(res)

                operacao = f"{self.calc_expr} = {res}"

                self.ultima_operacao = operacao
                self.ultimo_resultado = str(res)
                self.historico.append(operacao)

                self.calc_display_expr.configure(text=f"{self.calc_expr} =")
                self.calc_display.configure(text=str(res))

                self.calc_expr = str(res)

            except (SyntaxError, ValueError, ZeroDivisionError, TypeError, NameError, ArithmeticError):
                self.calc_display.configure(text=self.ultimo_resultado)

                if self.ultima_operacao:
                    self.calc_display_expr.configure(text=self.ultima_operacao)

                self.calc_expr = expressao_original

        elif char == '+/-':
            if self.calc_expr:
                if self.calc_expr.startswith('-'):
                    self.calc_expr = self.calc_expr[1:]
                else:
                    self.calc_expr = '-' + self.calc_expr

                self.calc_display.configure(text=self.calc_expr)

        else:
            if char in operadores:
                if not self.calc_expr:
                    if char == '-':
                        self.calc_expr = '-'
                    return

                if self.calc_expr[-1] in operadores:
                    self.calc_expr = self.calc_expr[:-1] + char
                else:
                    self.calc_expr += char
            else:
                self.calc_expr += char

            self.calc_display.configure(text=self.calc_expr if self.calc_expr else "0")

    def mostrar_historico(self):
        janela = ctk.CTkToplevel(self)
        janela.title("Histórico de Operações")
        janela.geometry("380x450")
        janela.resizable(False, False)

        ctk.CTkLabel(
            janela,
            text="HISTÓRICO",
            font=ctk.CTkFont(size=18, weight="bold")
        ).pack(pady=(15, 10))

        caixa = ctk.CTkTextbox(janela, width=330, height=300)
        caixa.pack(padx=20, pady=5)

        if self.historico:
            texto = "\n".join(
                f"{i + 1}. {operacao}"
                for i, operacao in enumerate(reversed(self.historico))
            )
        else:
            texto = "Nenhuma operação realizada ainda."

        caixa.insert("1.0", texto)
        caixa.configure(state="disabled")

        def limpar_historico():
            self.historico.clear()
            self.ultima_operacao = ""
            caixa.configure(state="normal")
            caixa.delete("1.0", "end")
            caixa.insert("1.0", "Histórico limpo.")
            caixa.configure(state="disabled")

        ctk.CTkButton(
            janela,
            text="Limpar Histórico",
            fg_color="#E65100",
            command=limpar_historico
        ).pack(pady=12)

    # ---------------------------------------------------------
    # ABA 2: DESCONTOS
    # ---------------------------------------------------------
    def setup_descontos(self):
        ctk.CTkLabel(self.tab_desc, text="💰 Valor Total do Débito:").pack(pady=(10, 2))
        self.desc_valor = ctk.CTkEntry(self.tab_desc, placeholder_text="0,00", width=300)
        self.desc_valor.pack(pady=5)

        ctk.CTkLabel(self.tab_desc, text="✨ Selecione um Desconto Rápido:").pack(pady=(15, 5))
        
        btn_frame = ctk.CTkFrame(self.tab_desc, fg_color="transparent")
        btn_frame.pack()

        descontos = [70, 60, 50, 40, 30, 20, 10]
        for idx, d in enumerate(descontos):
            btn = ctk.CTkButton(
                btn_frame, text=f"{d}%", width=40, height=30,
                fg_color="#1E88E5" if d != 30 else "#4CAF50",
                command=lambda pct=d: self.calc_desconto(pct)
            )
            btn.grid(row=0, column=idx, padx=2)

        ctk.CTkLabel(self.tab_desc, text="✏️ Digite o Desconto (%):").pack(pady=(15, 2))
        self.desc_custom = ctk.CTkEntry(self.tab_desc, placeholder_text="Ex: 15", width=300)
        self.desc_custom.pack(pady=5)

        ctk.CTkButton(self.tab_desc, text="Calcular Desconto Manual", fg_color="#FFB300", text_color="black", width=300, command=self.calc_desconto_manual).pack(pady=10)

        self.desc_resultado = ctk.CTkLabel(self.tab_desc, text="", font=ctk.CTkFont(size=13, weight="bold"))
        self.desc_resultado.pack(pady=10)

        ctk.CTkButton(self.tab_desc, text="Copiar Resultado", fg_color="#455A64", width=300, command=lambda: pyperclip.copy(self.desc_resultado.cget("text"))).pack(pady=5)

    def calc_desconto(self, pct):
        try:
            val = self.converter_numero(self.desc_valor.get())
            if val < 0:
                raise ValueError
            if pct < 0 or pct > 100:
                raise ValueError
            desc = val * (pct / 100)
            final = val - desc
            self.desc_resultado.configure(text=f"Desconto ({pct:g}%): R$ {desc:.2f} | Final: R$ {final:.2f}")
        except ValueError:
            self.desc_resultado.configure(text="Insira um valor válido maior ou igual a zero.")

    def calc_desconto_manual(self):
        try:
            pct = self.converter_numero(self.desc_custom.get())
            self.calc_desconto(pct)
        except ValueError:
            self.desc_resultado.configure(text="Insira uma porcentagem válida.")

    # ---------------------------------------------------------
    # ABA 3: MULTA
    # ---------------------------------------------------------
    def setup_multa(self):
        taxa_frame = ctk.CTkFrame(self.tab_multa, fg_color="transparent")
        taxa_frame.pack(pady=10)

        ctk.CTkLabel(taxa_frame, text="Taxa (%):").pack(side="left", padx=5)
        self.multa_taxa = ctk.CTkEntry(taxa_frame, width=60)
        self.multa_taxa.insert(0, "30.0")
        self.multa_taxa.pack(side="left", padx=5)
        ctk.CTkLabel(taxa_frame, text="*Padrão: 30%", font=ctk.CTkFont(size=10), text_color="gray").pack(side="left")

        ctk.CTkLabel(self.tab_multa, text="💰 Valor da Mensalidade:").pack(pady=(10, 2))
        self.multa_valor = ctk.CTkEntry(self.tab_multa, placeholder_text="0,00", width=300)
        self.multa_valor.pack(pady=5)

        ctk.CTkLabel(self.tab_multa, text="📅 Meses Pendentes:").pack(pady=(10, 2))
        self.multa_meses = ctk.CTkComboBox(self.tab_multa, values=[str(i) for i in range(1, 13)], width=300)
        self.multa_meses.pack(pady=5)

        ctk.CTkButton(self.tab_multa, text="Calcular Multa", fg_color="#29B6F6", text_color="black", width=300, command=self.calcular_multa).pack(pady=20)

        self.multa_resultado = ctk.CTkLabel(self.tab_multa, text="", font=ctk.CTkFont(size=13, weight="bold"))
        self.multa_resultado.pack(pady=10)

        ctk.CTkButton(self.tab_multa, text="Copiar Resultado", fg_color="#455A64", width=300, command=lambda: pyperclip.copy(self.multa_resultado.cget("text"))).pack(pady=5)

    def calcular_multa(self):
        try:
            val = self.converter_numero(self.multa_valor.get())
            meses = int(self.multa_meses.get())
            taxa = self.converter_numero(self.multa_taxa.get()) / 100

            if val < 0 or meses < 1 or taxa < 0:
                raise ValueError

            multa = (val * meses) * taxa
            total = (val * meses) + multa
            self.multa_resultado.configure(text=f"Multa: R$ {multa:.2f} | Total com Multa: R$ {total:.2f}")
        except (ValueError, TypeError):
            self.multa_resultado.configure(text="Preencha os campos corretamente.")

    # ---------------------------------------------------------
    # ABA 4: USO DIÁRIO (PRO-RATA)
    # ---------------------------------------------------------
    def setup_uso_diario(self):
        ctk.CTkLabel(self.tab_diario, text="💰 Valor da Mensalidade:").pack(pady=(10, 2))
        self.diario_valor = ctk.CTkEntry(self.tab_diario, placeholder_text="0,00", width=300)
        self.diario_valor.pack(pady=5)

        ctk.CTkLabel(self.tab_diario, text="📅 Período de Uso (dd/mm/aaaa ou dd/mm):").pack(pady=(10, 2))
        
        dates_frame = ctk.CTkFrame(self.tab_diario, fg_color="transparent")
        dates_frame.pack()
        
        self.dt_inicio = ctk.CTkEntry(dates_frame, placeholder_text="Início (ex: 17/02)", width=140)
        self.dt_inicio.pack(side="left", padx=5)
        
        ctk.CTkLabel(dates_frame, text="até").pack(side="left")
        
        self.dt_fim = ctk.CTkEntry(dates_frame, placeholder_text="Fim (ex: 20/02)", width=140)
        self.dt_fim.pack(side="left", padx=5)

        ctk.CTkLabel(self.tab_diario, text="Ou digite os dias manualmente:").pack(pady=(15, 2))
        self.diario_dias = ctk.CTkEntry(self.tab_diario, placeholder_text="Ex: 5", width=300)
        self.diario_dias.pack(pady=5)

        base_frame = ctk.CTkFrame(self.tab_diario, fg_color="transparent")
        base_frame.pack(pady=5)
        ctk.CTkLabel(base_frame, text="Dias Base:").pack(side="left", padx=5)
        self.dias_base = ctk.CTkComboBox(base_frame, values=["30", "31", "28"], width=70)
        self.dias_base.pack(side="left")

        ctk.CTkButton(self.tab_diario, text="Calcular Pro-rata", fg_color="#FFB74D", text_color="black", width=300, command=self.calc_prorata).pack(pady=15)

        self.diario_resultado = ctk.CTkLabel(self.tab_diario, text="Valor diário: R$ 0,00", font=ctk.CTkFont(size=13, weight="bold"))
        self.diario_resultado.pack(pady=5)

        ctk.CTkButton(self.tab_diario, text="Copiar Resultado", fg_color="#455A64", width=300, command=lambda: pyperclip.copy(self.diario_resultado.cget("text"))).pack(pady=5)

    def calc_prorata(self):
        try:
            val = self.converter_numero(self.diario_valor.get())
            base = int(self.dias_base.get())

            if val < 0 or base < 1:
                raise ValueError

            val_diario = val / base
            dias = 0

            if self.diario_dias.get().strip():
                dias = int(self.diario_dias.get().strip())
            elif self.dt_inicio.get().strip() and self.dt_fim.get().strip():
                inicio_texto = self.dt_inicio.get().strip()
                fim_texto = self.dt_fim.get().strip()
                ano_atual = datetime.now().year

                if len(inicio_texto.split("/")) == 3:
                    d1 = datetime.strptime(inicio_texto, "%d/%m/%Y")
                else:
                    d1 = datetime.strptime(f"{inicio_texto}/{ano_atual}", "%d/%m/%Y")

                if len(fim_texto.split("/")) == 3:
                    d2 = datetime.strptime(fim_texto, "%d/%m/%Y")
                else:
                    d2 = datetime.strptime(f"{fim_texto}/{ano_atual}", "%d/%m/%Y")

                if d2 < d1:
                    d2 = d2.replace(year=d2.year + 1)

                dias = (d2 - d1).days + 1

            if dias < 1:
                raise ValueError

            total = val_diario * dias
            self.diario_resultado.configure(text=f"Valor Diário: R$ {val_diario:.2f} | Total ({dias} dias): R$ {total:.2f}")
        except (ValueError, TypeError, OverflowError):
            self.diario_resultado.configure(text="Verifique as datas ou dias digitados.")

    # ---------------------------------------------------------
    # ABA 5: PARCELAMENTO
    # ---------------------------------------------------------
    def setup_parcelamento(self):
        ctk.CTkLabel(self.tab_parc, text="💰 Valor Total:").pack(pady=(10, 2))
        self.parc_valor = ctk.CTkEntry(self.tab_parc, placeholder_text="0,00", width=300)
        self.parc_valor.pack(pady=5)

        ctk.CTkLabel(self.tab_parc, text="📊 Qtd Parcelas:").pack(pady=(10, 2))
        self.parc_qtd = ctk.CTkEntry(self.tab_parc, placeholder_text="Ex: 3", width=300)
        self.parc_qtd.pack(pady=5)

        ctk.CTkLabel(self.tab_parc, text="📈 Juros a.m (%):").pack(pady=(10, 2))
        self.parc_juros = ctk.CTkEntry(self.tab_parc, width=300)
        self.parc_juros.insert(0, "0")
        self.parc_juros.pack(pady=5)

        ctk.CTkButton(self.tab_parc, text="Calcular", fg_color="#AB47BC", width=300, command=self.calc_parcelamento).pack(pady=20)

        self.parc_resultado = ctk.CTkLabel(self.tab_parc, text="", font=ctk.CTkFont(size=13, weight="bold"))
        self.parc_resultado.pack(pady=10)

        ctk.CTkButton(self.tab_parc, text="Copiar Resultado", fg_color="#455A64", width=300, command=lambda: pyperclip.copy(self.parc_resultado.cget("text"))).pack(pady=5)

    def calc_parcelamento(self):
        try:
            val = self.converter_numero(self.parc_valor.get())
            qtd = int(self.parc_qtd.get())
            juros = self.converter_numero(self.parc_juros.get()) / 100

            if val <= 0 or qtd < 1 or juros < 0:
                raise ValueError

            if juros == 0:
                parc_val = val / qtd
                total = val
            else:
                fator = (1 + juros) ** qtd
                parc_val = val * juros * fator / (fator - 1)
                total = parc_val * qtd

            self.parc_resultado.configure(text=f"{qtd}x de R$ {parc_val:.2f} | Total: R$ {total:.2f}")
        except (ValueError, ZeroDivisionError, OverflowError, TypeError):
            self.parc_resultado.configure(text="Preencha os campos corretamente.")

    def converter_numero(self, texto):
        texto = texto.strip().replace(" ", "")
        if not texto:
            raise ValueError

        if "," in texto:
            texto = texto.replace(".", "").replace(",", ".")

        valor = float(texto)
        if valor != valor or valor in (float("inf"), float("-inf")):
            raise ValueError
        return valor

    def avaliar_expressao_segura(self, expressao):
        operadores = {
            ast.Add: lambda a, b: a + b,
            ast.Sub: lambda a, b: a - b,
            ast.Mult: lambda a, b: a * b,
            ast.Div: lambda a, b: a / b,
        }

        def calcular(no):
            if isinstance(no, ast.Expression):
                return calcular(no.body)
            if isinstance(no, ast.Constant) and isinstance(no.value, (int, float)):
                return no.value
            if isinstance(no, ast.UnaryOp) and isinstance(no.op, (ast.UAdd, ast.USub)):
                valor = calcular(no.operand)
                return valor if isinstance(no.op, ast.UAdd) else -valor
            if isinstance(no, ast.BinOp) and type(no.op) in operadores:
                esquerda = calcular(no.left)
                direita = calcular(no.right)
                return operadores[type(no.op)](esquerda, direita)
            raise ValueError("Expressão inválida")

        arvore = ast.parse(expressao, mode="eval")
        return calcular(arvore)

if __name__ == "__main__":
    app = CalculadoraFinanceira()
    app.mainloop()