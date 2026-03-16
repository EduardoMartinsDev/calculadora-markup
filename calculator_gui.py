import customtkinter as ctk
from tkinter import messagebox
import datetime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


class CalculadoraMarkup(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Calculadora de Markup")
        self.geometry("520x660")
        self.minsize(480, 600)
        self.resizable(True, True)

        self.historico: list[tuple[str, str]] = []

        self._build_ui()

    # ------------------------------------------------------------------ #
    #  UI BUILDER                                                          #
    # ------------------------------------------------------------------ #

    def _build_ui(self):
        # ── Header ──────────────────────────────────────────────────────
        header = ctk.CTkFrame(self, fg_color="#0d1b2a", corner_radius=0, height=70)
        header.pack(fill="x")
        header.pack_propagate(False)

        ctk.CTkLabel(
            header,
            text="  Calculadora de Markup",
            font=ctk.CTkFont(family="Segoe UI", size=22, weight="bold"),
            text_color="#2ec4b6",
            anchor="w",
        ).pack(side="left", padx=20, pady=15)

        ctk.CTkLabel(
            header,
            text="v2.0",
            font=ctk.CTkFont(size=11),
            text_color="#4a6580",
        ).pack(side="right", padx=20)

        # ── Tabs ────────────────────────────────────────────────────────
        self.tabs = ctk.CTkTabview(self, anchor="nw")
        self.tabs.pack(fill="both", expand=True, padx=15, pady=(10, 15))

        for name in ("Preço de Venda", "% de Markup", "Margem de Lucro", "Histórico"):
            self.tabs.add(name)

        self._build_tab_preco()
        self._build_tab_markup()
        self._build_tab_margem()
        self._build_tab_historico()

    # ── Tab 1: Preço de Venda ──────────────────────────────────────────

    def _build_tab_preco(self):
        f = self.tabs.tab("Preço de Venda")

        self._section_label(f, "Calcule o preço de venda a partir do custo e do markup.")

        self._field_label(f, "Custo do Produto (R$)")
        self.custo1 = self._entry(f, "Ex: 100,00")

        self._field_label(f, "Markup (%)")
        self.markup1 = self._entry(f, "Ex: 30")

        self._calc_button(f, self._calc_preco)

        self.res1 = self._result_card(f)
        self.copy1 = self._copy_button(f, lambda: self._copiar(self.res1))

        for w in (self.custo1, self.markup1):
            w.bind("<Return>", lambda _e: self._calc_preco())

    # ── Tab 2: % de Markup ────────────────────────────────────────────

    def _build_tab_markup(self):
        f = self.tabs.tab("% de Markup")

        self._section_label(f, "Descubra o markup aplicado entre custo e preço de venda.")

        self._field_label(f, "Custo do Produto (R$)")
        self.custo2 = self._entry(f, "Ex: 100,00")

        self._field_label(f, "Preço de Venda (R$)")
        self.venda2 = self._entry(f, "Ex: 130,00")

        self._calc_button(f, self._calc_markup)

        self.res2 = self._result_card(f)
        self.copy2 = self._copy_button(f, lambda: self._copiar(self.res2))

        for w in (self.custo2, self.venda2):
            w.bind("<Return>", lambda _e: self._calc_markup())

    # ── Tab 3: Margem de Lucro ────────────────────────────────────────

    def _build_tab_margem(self):
        f = self.tabs.tab("Margem de Lucro")

        info = ctk.CTkFrame(f, fg_color="#0d2137", corner_radius=8)
        info.pack(fill="x", padx=5, pady=(10, 5))
        ctk.CTkLabel(
            info,
            text="Markup incide sobre o custo  •  Margem incide sobre o preço de venda\n"
                 "Markup 30% ≠ Margem 30%  →  Markup 30% = Margem 23,08%",
            font=ctk.CTkFont(size=11),
            text_color="#7eb8d4",
            justify="left",
        ).pack(padx=12, pady=8, anchor="w")

        self._field_label(f, "Custo do Produto (R$)")
        self.custo3 = self._entry(f, "Ex: 100,00")

        self._field_label(f, "Margem de Lucro desejada (%)")
        self.margem3 = self._entry(f, "Ex: 23,08  (deve ser < 100%)")

        self._calc_button(f, self._calc_margem)

        self.res3 = self._result_card(f)
        self._copy_button(f, lambda: self._copiar(self.res3))

        for w in (self.custo3, self.margem3):
            w.bind("<Return>", lambda _e: self._calc_margem())

    # ── Tab 4: Histórico ──────────────────────────────────────────────

    def _build_tab_historico(self):
        f = self.tabs.tab("Histórico")

        ctk.CTkLabel(
            f,
            text="Últimos cálculos realizados nesta sessão",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#aaaaaa",
        ).pack(pady=(12, 4))

        self.hist_scroll = ctk.CTkScrollableFrame(f)
        self.hist_scroll.pack(fill="both", expand=True, padx=5, pady=5)

        self._empty_hist_label = ctk.CTkLabel(
            self.hist_scroll,
            text="Nenhum cálculo realizado ainda.",
            text_color="#555555",
            font=ctk.CTkFont(size=12),
        )
        self._empty_hist_label.pack(pady=20)

        ctk.CTkButton(
            f,
            text="Limpar Histórico",
            height=36,
            fg_color="#2a1a1a",
            hover_color="#5c1a1a",
            command=self._limpar_historico,
        ).pack(fill="x", padx=5, pady=(4, 8))

    # ------------------------------------------------------------------ #
    #  WIDGET HELPERS                                                      #
    # ------------------------------------------------------------------ #

    def _section_label(self, parent, text: str):
        ctk.CTkLabel(
            parent, text=text,
            font=ctk.CTkFont(size=12),
            text_color="#6a8a6a",
            wraplength=440,
            justify="left",
        ).pack(anchor="w", padx=5, pady=(10, 4))

    def _field_label(self, parent, text: str):
        ctk.CTkLabel(
            parent, text=text,
            font=ctk.CTkFont(size=13),
        ).pack(anchor="w", padx=5, pady=(12, 2))

    def _entry(self, parent, placeholder: str) -> ctk.CTkEntry:
        e = ctk.CTkEntry(
            parent,
            placeholder_text=placeholder,
            height=44,
            font=ctk.CTkFont(size=14),
            border_color="#2ec4b6",
        )
        e.pack(fill="x", padx=5)
        return e

    def _calc_button(self, parent, command):
        ctk.CTkButton(
            parent,
            text="Calcular",
            height=44,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#1a6b4a",
            hover_color="#0f4f36",
            command=command,
        ).pack(fill="x", padx=5, pady=(16, 8))

    def _result_card(self, parent) -> ctk.CTkLabel:
        card = ctk.CTkFrame(parent, fg_color="#0f2b1f", corner_radius=10)
        card.pack(fill="x", padx=5)
        lbl = ctk.CTkLabel(
            card,
            text="Preencha os campos e clique em Calcular",
            font=ctk.CTkFont(size=13),
            text_color="#446655",
            wraplength=420,
            justify="center",
        )
        lbl.pack(pady=18, padx=10)
        return lbl

    def _copy_button(self, parent, command) -> ctk.CTkButton:
        btn = ctk.CTkButton(
            parent,
            text="Copiar resultado",
            height=34,
            font=ctk.CTkFont(size=12),
            fg_color="#1c2c1c",
            hover_color="#2a3e2a",
            command=command,
        )
        btn.pack(fill="x", padx=5, pady=(6, 0))
        return btn

    # ------------------------------------------------------------------ #
    #  CALCULATIONS                                                        #
    # ------------------------------------------------------------------ #

    def _calc_preco(self):
        custo = self._parse(self.custo1.get())
        markup = self._parse(self.markup1.get())

        if custo is None or markup is None:
            return self._err("Valores inválidos. Use números com ponto ou vírgula.")
        if custo <= 0:
            return self._err("O custo deve ser maior que zero.")
        if markup < 0:
            return self._err("O markup não pode ser negativo.")

        venda = custo * (1 + markup / 100.0)
        lucro = venda - custo

        texto = f"Preço de Venda:  {self._brl(venda)}\nLucro bruto:        {self._brl(lucro)}"
        self._set_result(self.res1, texto)
        self._add_hist(f"[Preço de Venda]  Custo {self._brl(custo)} + Markup {markup:.2f}%  →  {self._brl(venda)}")

    def _calc_markup(self):
        custo = self._parse(self.custo2.get())
        venda = self._parse(self.venda2.get())

        if custo is None or venda is None:
            return self._err("Valores inválidos. Use números com ponto ou vírgula.")
        if custo <= 0:
            return self._err("O custo deve ser maior que zero.")
        if venda <= custo:
            return self._err("Preço de venda deve ser maior que o custo.")

        markup = (venda / custo - 1) * 100.0
        margem = (1 - custo / venda) * 100.0

        texto = f"Markup aplicado:  {markup:.2f}%\nMargem de lucro:  {margem:.2f}%"
        self._set_result(self.res2, texto)
        self._add_hist(
            f"[% Markup]  Custo {self._brl(custo)} → Venda {self._brl(venda)}"
            f"  →  Markup {markup:.2f}%  |  Margem {margem:.2f}%"
        )

    def _calc_margem(self):
        custo = self._parse(self.custo3.get())
        margem = self._parse(self.margem3.get())

        if custo is None or margem is None:
            return self._err("Valores inválidos. Use números com ponto ou vírgula.")
        if custo <= 0:
            return self._err("O custo deve ser maior que zero.")
        if margem <= 0 or margem >= 100:
            return self._err("A margem deve estar entre 0% e 100% (exclusive).")

        venda = custo / (1 - margem / 100.0)
        markup = (venda / custo - 1) * 100.0
        lucro = venda - custo

        texto = (
            f"Preço de Venda:         {self._brl(venda)}\n"
            f"Lucro bruto:               {self._brl(lucro)}\n"
            f"Markup equivalente:  {markup:.2f}%"
        )
        self._set_result(self.res3, texto)
        self._add_hist(
            f"[Margem]  Custo {self._brl(custo)} + Margem {margem:.2f}%"
            f"  →  {self._brl(venda)}  (Markup {markup:.2f}%)"
        )

    # ------------------------------------------------------------------ #
    #  UTILITIES                                                           #
    # ------------------------------------------------------------------ #

    @staticmethod
    def _parse(text: str) -> float | None:
        try:
            return float(text.strip().replace(",", "."))
        except ValueError:
            return None

    @staticmethod
    def _brl(value: float) -> str:
        """Formata valor no padrão brasileiro: R$ 1.234,56"""
        s = f"{value:,.2f}"                  # "1,234.56"
        s = s.replace(",", "X").replace(".", ",").replace("X", ".")  # "1.234,56"
        return f"R$ {s}"

    @staticmethod
    def _err(msg: str):
        messagebox.showerror("Erro de entrada", msg)

    def _set_result(self, label: ctk.CTkLabel, text: str):
        label.configure(
            text=text,
            text_color="#2ec4b6",
            font=ctk.CTkFont(size=14, weight="bold"),
        )

    def _copiar(self, label: ctk.CTkLabel):
        texto = label.cget("text")
        self.clipboard_clear()
        self.clipboard_append(texto)
        self.update()
        messagebox.showinfo("Copiado!", "Resultado copiado para a área de transferência.")

    def _add_hist(self, texto: str):
        if len(self.historico) == 0:
            self._empty_hist_label.pack_forget()

        hora = datetime.datetime.now().strftime("%H:%M:%S")
        ctk.CTkLabel(
            self.hist_scroll,
            text=f"[{hora}]  {texto}",
            font=ctk.CTkFont(size=11),
            text_color="#88aa99",
            anchor="w",
            wraplength=420,
            justify="left",
        ).pack(anchor="w", padx=6, pady=3, fill="x")

        self.historico.append((hora, texto))

    def _limpar_historico(self):
        for w in self.hist_scroll.winfo_children():
            w.destroy()
        self.historico.clear()
        self._empty_hist_label = ctk.CTkLabel(
            self.hist_scroll,
            text="Nenhum cálculo realizado ainda.",
            text_color="#555555",
            font=ctk.CTkFont(size=12),
        )
        self._empty_hist_label.pack(pady=20)


if __name__ == "__main__":
    app = CalculadoraMarkup()
    app.mainloop()
