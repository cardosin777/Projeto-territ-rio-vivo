import tkinter as tk
from tkinter import messagebox, scrolledtext
from typing import List

# --- ESTILOS GLOBAIS ---
FONTE_TITULO = ('Arial', 20, 'bold')
FONTE_LABEL = ('Verdana', 10, 'bold')
FONTE_TEXTO = ('Verdana', 10)
COR_FUNDO_PRINCIPAL = "#F0F8FF" 
COR_PRIMARIA = "#2F4F4F"        
COR_SECUNDARIA = "#A0522D"      
COR_SUCESSO = "#3CB371"         

# ==============================================================================
# MÓDULO 1: CLASSES DE SABER (POO)
# ==============================================================================

class SaberAncestral:
    """CLASSE BASE: Define atributos comuns a qualquer saber."""
    def __init__(self, titulo: str, comunidade_origem: str, guardiao: str):
        self._titulo = titulo 
        self._comunidade_origem = comunidade_origem
        self._guardiao = guardiao

    def get_titulo(self):
        return self._titulo
    
    def get_comunidade(self):
        return self._comunidade_origem

    def exibir_detalhes(self):
        return (f"Título: {self._titulo}\n"
                f"Comunidade: {self._comunidade_origem}\n"
                f"Guardião: {self._guardiao}")

class NarrativaTradicional(SaberAncestral):
    """Representa Lendas, histórias orais e mitos. Herda de SaberAncestral."""
    def __init__(self, titulo, comunidade_origem, guardiao, tipo_lenda, historia_completa: str, url_audio="N/A"):
        super().__init__(titulo, comunidade_origem, guardiao) 
        self._tipo_lenda = tipo_lenda
        self._historia_completa = historia_completa 
        self._url_audio = url_audio

    def exibir_detalhes(self):
        detalhes_base = super().exibir_detalhes()
        return (f"--- NARRATIVA TRADICIONAL ---\n"
                f"{detalhes_base}\n"
                f"Tipo: {self._tipo_lenda}\n"
                f"Mídia (URL): {self._url_audio}\n"
                f"\n[ HISTÓRIA COMPLETA ]\n\n"
                f"{self._historia_completa}")

class RemedioTradicional(SaberAncestral):
    """Representa receitas de remédios. Herda de SaberAncestral."""
    def __init__(self, titulo, comunidade_origem, guardiao, plantas_usadas: List[str], modo_preparo: str):
        super().__init__(titulo, comunidade_origem, guardiao)
        self._plantas_usadas = plantas_usadas
        self._modo_preparo = modo_preparo 
        
    def exibir_detalhes(self):
        detalhes_base = super().exibir_detalhes()
        return (f"--- REMÉDIO TRADICIONAL ---\n"
                f"{detalhes_base}\n"
                f"Plantas (Ingredientes): {', '.join(self._plantas_usadas)}\n"
                f"\n[ MODO DE PREPARO ]\n\n"
                f"{self._modo_preparo}")

# ==============================================================================
# MÓDULO 2: CLASSE DE GESTÃO (POO) - COM BUSCA INTELIGENTE
# ==============================================================================

class AcervoDigital:
    """Gerencia as coleções de saberes (COMPOSIÇÃO)."""
    def __init__(self):
        self.narrativas = []
        self.remedios = []
        self._popular_dados_iniciais()

    def _popular_dados_iniciais(self):
        """Cria e armazena os dados iniciais. (Com 40 remédios e exemplos de lendas)"""
        
        # --- LENDAS INICIAIS (EXEMPLOS) ---
        lenda_cobra = NarrativaTradicional(
            "A Cobra Grande da Amazônia", "Quilombo do Curiaú (AP)", "Seu Zé", "Mito",
            "A Cobra Grande é uma entidade mítica amazônica que, segundo a lenda, dorme sob os rios e causa maremotos e mudanças no curso d'água quando se move. Ela é guardiã das águas e das florestas, protegendo o território dos invasores. Muitos pescadores contam que a viram deslizando pelas águas, iluminada pela lua." 
        )
        self.adicionar_saber(lenda_cobra)
        
        causo_boto = NarrativaTradicional(
            "Causo do Boto Encantado", "Comunidade de Viseu", "Dona Chiquinha", "Causo de Visagem",
            "Dizem que nas noites de festa junina, o boto se transforma em um rapaz elegante, de chapéu branco, que seduz as moças na beira do rio. Ele sempre some antes do amanhecer, deixando o perfume forte de mato e o mistério de uma nova gravidez na comunidade." 
        )
        self.adicionar_saber(causo_boto)

        # --- 40 REMÉDIOS TRADICIONAIS ---
        
        comu = "Domínio Popular"
        guar = "Acervo Comunitário"

        # 1. Bálsamo de copaíba
        self.adicionar_saber(RemedioTradicional(
            "Bálsamo de copaíba para inflamações", comu, guar, 
            ["resina de copaíba"], 
            "A resina é aplicada diretamente na pele limpa da área inflamada, duas a três vezes ao dia. Pode-se aquecer levemente a resina para melhor se espalhar."
        ))
        
        # 2. Chá de andiroba para dores
        self.adicionar_saber(RemedioTradicional(
            "Chá de andiroba para dores musculares", comu, guar, 
            ["folhas de andiroba"], 
            "Folhagem fresca ou seca é colocada para ferver em 1 litro de água por 10 minutos. Após esfriar, coar e beber 1 a 2 xícaras ao dia."
        ))
        
        # 3. Pomada de urucum para cicatrização
        self.adicionar_saber(RemedioTradicional(
            "Pomada de urucum para cicatrização", comu, guar, 
            ["pó de urucum", "óleo de babaçu"], 
            "Mistura de pó de urucum com óleo de babaçu até formar uma pasta aquosa. Aplique sobre a ferida limpa, troque diariamente."
        ))
        
        # 4. Chá de folhas de cumaru para resfriados
        self.adicionar_saber(RemedioTradicional(
            "Chá de folhas de cumaru para resfriados", comu, guar, 
            ["folhas de cumaru"], 
            "Ferva 4 a 5 folhas em 500 ml de água por 15 minutos. Coar e tomar duas vezes ao dia."
        ))
        
        # 5. Cataplasma de folhas de jatrófa para dor de cabeça
        self.adicionar_saber(RemedioTradicional(
            "Cataplasma de folhas de jatrófa para dor de cabeça", comu, guar, 
            ["folhas amassadas de jatrófa"], 
            "Folhas frescas amassadas são envolvidas em pano limpo e aplicadas na testa ou região da dor. Trocar a cada 2 horas."
        ))
        
        # 6. Chá de folhas de barbatimão para machucados
        self.adicionar_saber(RemedioTradicional(
            "Chá de folhas de barbatimão para machucados", comu, guar, 
            ["casca ou folhas de barbatimão"], 
            "Ferva a casca ou folhas por 15 minutos em 500 ml de água, coar e aplicar como lavagem ou beber em pequenas doses."
        ))
        
        # 7. Cuidado com óleo de andiroba para picadas de inserção
        self.adicionar_saber(RemedioTradicional(
            "Cuidado com óleo de andiroba para picadas de inserção", comu, guar, 
            ["óleo de andiroba"], 
            "Aplique uma pequena quantidade diretamente na picada de inseto, massageando levemente para aliviar a experiência."
        ))

        # 8. Chá de erva-baleeira para dores articulares
        self.adicionar_saber(RemedioTradicional(
            "Chá de erva-baleeira para dores articulares", comu, guar, 
            ["folhas de erva-baleeira"], 
            "Ferver folhas por 10 minutos, coar e beber 2 vezes ao dia."
        ))
        
        # 9. Infusão de folhas de trombadinha para dor de estômago
        self.adicionar_saber(RemedioTradicional(
            "Infusão de folhas de trombadinha para dor de estômago", comu, guar, 
            ["folhas de trombadinha"], 
            "Folhas frescas colocadas em água quente e deixadas 10 minutos em reserva, coar e beber em doses pequenas ao longo do dia."
        ))
        
        # 10. Chá de folhas de mururu para inflamações na pele
        self.adicionar_saber(RemedioTradicional(
            "Chá de folhas de mururu para inflamações na pele", comu, guar, 
            ["Folhas de mururu"], 
            "Prepare com folhas secas por infusão, coar e aplicar como compressas na pele."
        ))
        
        # 11. Banho terapêutico com folhas de ajuru para relaxamento
        self.adicionar_saber(RemedioTradicional(
            "Banho terapêutico com folhas de ajuru para relaxamento", comu, guar, 
            ["folhas de ajuru"], 
            "Ferva folhas em água e use a água para banho matinal por 15 minutos, para relaxar."
        ))
        
        # 12. Chá de folhas de jambu para dores de dente
        self.adicionar_saber(RemedioTradicional(
            "Chá de folhas de jambu para dores de dente", comu, guar, 
            ["folhas de jambu"], 
            "Folhas ferver e flores 10 minutos, coar e usar para bochechos."
        ))

        # 13. Pomada de óleo de babaçu para queimaduras
        self.adicionar_saber(RemedioTradicional(
            "Pomada de óleo de babaçu para queimaduras", comu, guar, 
            ["óleo de babaçu"], 
            "Aplique óleo puro sobre queimaduras superficiais várias vezes ao dia."
        ))
        
        # 14. Chá de folhas de sapucaia para problemas renais
        self.adicionar_saber(RemedioTradicional(
            "Chá de folhas de sapucaia para problemas renais", comu, guar, 
            ["folhas de sapucaia"], 
            "Folhas secas em infusão, beber em pequenas doses, evitar uso contínuo."
        ))
        
        # 15. Infusão de folhas de guaraná para aumentar energia
        self.adicionar_saber(RemedioTradicional(
            "Infusão de folhas de guaraná para aumentar energia", comu, guar, 
            ["folhas de guaraná"], 
            "Folhas frescas em água quente, coar e consumir lentamente."
        ))
        
        # 16. Cataplasma com folhas de melão-de-são-caetano para feridas
        self.adicionar_saber(RemedioTradicional(
            "Cataplasma com folhas de melão-de-são-caetano para feridas", comu, guar, 
            ["folhas amassadas de melão-de-são-caetano"], 
            "Folhas frescas amassadas em pano, aplicadas sobre feridas, trocando várias vezes ao dia."
        ))

        # 17. Chá de casca de jenipapo para inflamações
        self.adicionar_saber(RemedioTradicional(
            "Chá de casca de jenipapo para inflamações", comu, guar, 
            ["casca de jenipapo"], 
            "Casca fervida em água, coada e usada para lavar ou beber."
        ))
        
        # 18. Chá de folhas de assa-peixe para cólicas menstruais
        self.adicionar_saber(RemedioTradicional(
            "Chá de folhas de assa-peixe para cólicas menstruais", comu, guar, 
            ["folhas de assa-peixe"], 
            "Preparar infusão de folha seca, beber durante as cólicas."
        ))
        
        # 19. Pomada de resina de jataí para feridas e picadas
        self.adicionar_saber(RemedioTradicional(
            "Pomada de resina de jataí para feridas e picadas", comu, guar, 
            ["resina de abelha jataí"], 
            "Aplique diretamente sobre feridas e picadas para cicatrização."
        ))
        
        # 20. Chá de folhas de guanxuma para reumatismo
        self.adicionar_saber(RemedioTradicional(
            "Chá de folhas de guanxuma para reumatismo", comu, guar, 
            ["folhas de guanxuma"], 
            "Folhas secas em infusão, tomar para interrupção de dores reumáticas."
        ))

        # 21. Chá de folhas de cipó para dor de cabeça
        self.adicionar_saber(RemedioTradicional(
            "Chá de folhas de cipó para dor de cabeça", comu, guar, 
            ["folhas secas de cipó"], 
            "Ferva as folhas em água por 10 minutos. Coar e tomar como chá."
        ))

        # 22. Infusão de folhas de carapanaúba para inflamações
        self.adicionar_saber(RemedioTradicional(
            "Infusão de folhas de carapanaúba para inflamações", comu, guar, 
            ["folhas de carapanaúba"], 
            "Colocar as folhas em água fervente, deixar em infusão por 15 minutos. Tomar para aliviar inflamações."
        ))

        # 23. Chá de folhas de sara-tudo para gripe
        self.adicionar_saber(RemedioTradicional(
            "Chá de folhas de sara-tudo para gripe", comu, guar, 
            ["Folhas de sara-tudo"], 
            "Ferva em água e beba o chá quente para combater os sintomas de gripe."
        ))
        
        # 24. Cataplasma de folha de bananeira para feridas
        self.adicionar_saber(RemedioTradicional(
            "Cataplasma de folha de bananeira para feridas", comu, guar, 
            ["folhas frescas de bananeira amassadas"], 
            "Amassar as folhas e aplicar diretamente sobre a ferida para cicatrização."
        ))
        
        # 25. Chá de folhas de ipê-roxo para infecção respiratória
        self.adicionar_saber(RemedioTradicional(
            "Chá de folhas de ipê-roxo para infecção respiratória", comu, guar, 
            ["casca de ipê-roxo"], 
            "Ferva a casca em água por 20 minutos. Consumir para aliviar infecções."
        ))
        
        # 26. Gargarejo com infusão de erva-cidreira para dor de garganta
        self.adicionar_saber(RemedioTradicional(
            "Gargarejo com infusão de erva-cidreira para dor de garganta", comu, guar, 
            ["folhas de erva-cidreira"], 
            "Fazer um chá forte e usar para gargarejar várias vezes ao dia."
        ))

        # 27. Banho com folhas de guaraná para febre
        self.adicionar_saber(RemedioTradicional(
            "Banho com folhas de guaraná para febre", comu, guar, 
            ["folhas de guaraná"], 
            "Prepare um banho com infusão das folhas para reduzir a febre."
        ))
        
        # 28. Cataplasma de argila com ervas para dor muscular
        self.adicionar_saber(RemedioTradicional(
            "Cataplasma de argila com ervas para dor muscular", comu, guar, 
            ["argila fina", "folhas de urtiga", "alecrim"], 
            "Mistura de argila com folhas amassadas, aplicar sobre músculos doloridos."
        ))
        
        # 29. Chá de folhas de murici para diarreia
        self.adicionar_saber(RemedioTradicional(
            "Chá de folhas de murici para diarreia", comu, guar, 
            ["folhas de murici"], 
            "Prepare o chá com folhas e tome em pequenas doses para combater a diarreia."
        ))
        
        # 30. Chá de folhas de jambu para dores de cabeça
        self.adicionar_saber(RemedioTradicional(
            "Chá de folhas de jambu para dores de cabeça", comu, guar, 
            ["folhas de jambu"], 
            "Preparar chá com folhas frescas e tomar para quebrar a dor."
        ))

        # 31. Infusão de semente de abacate para jogar
        self.adicionar_saber(RemedioTradicional(
            "Infusão de semente de abacate para jogar", comu, guar, 
            ["sementes de abacate moídas"], 
            "Ferver sementes em água por 10 minutos, coar e beber."
        ))
        
        # 32. Bálsamo de resina de copaíba para inflamação da pele
        self.adicionar_saber(RemedioTradicional(
            "Bálsamo de resina de copaíba para inflamação da pele", comu, guar, 
            ["resina de copaíba"], 
            "Aplicar diretamente sobre áreas inflamadas."
        ))

        # 33. Chá de folhas de guaco para bronquite
        self.adicionar_saber(RemedioTradicional(
            "Chá de folhas de guaco para bronquite", comu, guar, 
            ["Folhas de guaco"], 
            "Preparar chá e tomar para aliviar bronquite e jogar."
        ))
        
        # 34. Compressão de folhas de babosa para queimaduras
        self.adicionar_saber(RemedioTradicional(
            "Compressa de folhas de babosa para queimaduras", comu, guar, 
            ["Folhas de babosa"], 
            "Extrair gel da babosa e aplicar sobre a queimadura."
        ))
        
        # 35. Chá de casca de aroeira para dor de dente
        self.adicionar_saber(RemedioTradicional(
            "Chá de casca de aroeira para dor de dente", comu, guar, 
            ["casca de aroeira"], 
            "Ferva a casca em água e use o chá como bochecho."
        ))
        
        # 36. Chá de folhas de ingá para inflamação nos olhos
        self.adicionar_saber(RemedioTradicional(
            "Chá de folhas de ingá para inflamação nos olhos", comu, guar, 
            ["folhas de ingá"], 
            "Fazer chá e usar como compressa nos olhos."
        ))

        # 37. Infusão de folhas de andiroba para picadas de inserção
        self.adicionar_saber(RemedioTradicional(
            "Infusão de folhas de andiroba para picadas de inserção", comu, guar, 
            ["folhas de andiroba"], 
            "Aplicar a infusão diretamente sobre picadas para aliviar a excitação."
        ))

        # 38. Chá de erva-doce para cólica
        self.adicionar_saber(RemedioTradicional(
            "Chá de erva-doce para cólica", comu, guar, 
            ["sementes de erva-doce"], 
            "Preparar chá com sementes e beber para aliviar cólicas."
        ))
        
        # 39. Chá de folhas de guanxuma para reumatismo
        self.adicionar_saber(RemedioTradicional(
            "Chá de folhas de guanxuma para reumatismo", comu, guar, 
            ["folhas de guanxuma"], 
            "Fazer chá e tomar regularmente para aliviar dores reumáticas."
        ))
        
        # 40. Massagem com óleo de pequi para dores articulares
        self.adicionar_saber(RemedioTradicional(
            "Massagem com óleo de pequi para dores articulares", comu, guar, 
            ["óleo extraído do pequi"], 
            "Aquecer o óleo e fazer massagem nas articulações doloridas."
        ))


    def adicionar_saber(self, saber: SaberAncestral):
        if isinstance(saber, NarrativaTradicional):
            self.narrativas.append(saber)
        elif isinstance(saber, RemedioTradicional):
            self.remedios.append(saber)

    # NOVO: Lógica de busca inteligente por categoria
    def buscar_saberes(self, termo_busca: str) -> List[SaberAncestral]:
        termo = termo_busca.lower().strip()
        if not termo: return []
        
        # 1. BUSCA INTELIGENTE POR CATEGORIA
        if "remedio" in termo or "remedios" in termo or "fitoterapico" in termo:
            return self.remedios
        if "lenda" in termo or "lendas" in termo or "historia" in termo:
            return self.narrativas

        # 2. BUSCA GERAL (Se não for categoria específica)
        resultados = []
        todos_saberes = self.narrativas + self.remedios
        
        for saber in todos_saberes:
            encontrado = False
            if termo in saber._titulo.lower() or termo in saber._comunidade_origem.lower():
                encontrado = True
            
            if isinstance(saber, RemedioTradicional) and (termo in ', '.join(saber._plantas_usadas).lower() or termo in saber._modo_preparo.lower()):
                 encontrado = True
                     
            elif isinstance(saber, NarrativaTradicional) and termo in saber._historia_completa.lower():
                 encontrado = True
            
            if encontrado:
                resultados.append(saber)

        return resultados
    
    def registrar_nova_narrativa(self, titulo, comunidade, guardiao, tipo_lenda, historia_completa, url_audio="N/A"):
        nova_lenda = NarrativaTradicional(titulo, comunidade, guardiao, tipo_lenda, historia_completa, url_audio)
        self.adicionar_saber(nova_lenda)
        return f"Narrativa '{titulo}' adicionada ao Acervo com sucesso!"

    def registrar_novo_remedio(self, titulo, comunidade, guardiao, plantas_str, modo_preparo):
        plantas_list = [p.strip() for p in plantas_str.split(',') if p.strip()]
        novo_remedio = RemedioTradicional(titulo, comunidade, guardiao, plantas_list, modo_preparo)
        self.adicionar_saber(novo_remedio)
        return f"Remédio '{titulo}' adicionado ao Acervo com sucesso!"


# ==============================================================================
# MÓDULO 3: GERENCIAMENTO DE TELAS (Navegação por Frames)
# ==============================================================================

class GerenciadorDeTelas:
    """Controla qual Frame (tela) está visível na Janela principal."""
    def __init__(self, master, sistema):
        self.master = master
        self.master.title("TERRITÓRIO VIVO")
        self.master.geometry("700x550")
        self.master.configure(bg=COR_FUNDO_PRINCIPAL)
        
        self.sistema = sistema
        self.frames = {}

        container = tk.Frame(master)
        container.pack(side="top", fill="both", expand=True)
        
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        for F in (TelaBusca, TelaResultados, TelaDetalhes, TelaContribuicao):
            page_name = F.__name__
            frame = F(parent=container, controller=self, sistema=sistema)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew") 

        self.mostrar_frame("TelaBusca")

    def mostrar_frame(self, page_name, data=None):
        frame = self.frames[page_name]
        
        if data is not None and hasattr(frame, 'carregar_dados'):
            frame.carregar_dados(data)
            
        frame.tkraise()


class TelaBusca(tk.Frame):
    """Tela 1: Busca, Contribuição e Centralização."""
    def __init__(self, parent, controller, sistema):
        tk.Frame.__init__(self, parent, bg=COR_FUNDO_PRINCIPAL)
        self.controller = controller
        self.sistema = sistema
        
        self.frame_main = tk.Frame(self, bg=COR_FUNDO_PRINCIPAL)
        self.frame_main.pack(expand=True, padx=40, pady=40) 

        lbl_titulo = tk.Label(self.frame_main, text="TERRITÓRIO VIVO", 
                              font=FONTE_TITULO, 
                              bg=COR_PRIMARIA, 
                              fg="white", 
                              pady=15, 
                              relief=tk.FLAT)
        lbl_titulo.pack(fill='x', padx=0, pady=(0, 30))

        frame_busca = tk.Frame(self.frame_main, bg=COR_FUNDO_PRINCIPAL)
        frame_busca.pack(pady=10, fill='x')

        self.entry_busca = tk.Entry(frame_busca, 
                                     width=30, 
                                     font=FONTE_TEXTO, 
                                     relief=tk.GROOVE)
        self.entry_busca.pack(side='left', expand=True, fill='x', padx=(0, 5))
        
        tk.Button(frame_busca, 
                  text="BUSCAR", 
                  command=self.executar_busca, 
                  bg=COR_SECUNDARIA, 
                  fg="white", 
                  font=FONTE_TEXTO,
                  relief=tk.FLAT).pack(side='left', padx=(5, 0))

        tk.Label(self.frame_main, 
                 text="Pesquise por Título, Comunidade ou Ingrediente.", 
                 font=('Verdana', 9), 
                 bg=COR_FUNDO_PRINCIPAL, 
                 fg=COR_PRIMARIA).pack(pady=5)
        
        tk.Button(self.frame_main, 
                  text="ENVIAR NOVA CONTRIBUIÇÃO DE SABER", 
                  command=self.abrir_contribuicao, 
                  bg=COR_SUCESSO, 
                  fg="white", 
                  font=FONTE_LABEL,
                  relief=tk.RAISED,
                  pady=8).pack(pady=20, fill='x')

        tk.Button(self.frame_main, text="SAIR", 
                  command=self.controller.master.quit, 
                  bg="#FF6347", 
                  fg="white",
                  relief=tk.FLAT).pack(pady=10)
        
        contribuidores = "Desenvolvido por: DEYVISON WAYNES A. CARDOSO, JÚLIO C. WAI WAI, MARCOS M. P. BRAGA, FABIANA F. WAI WAI"
        
        tk.Label(self.frame_main,
                 text=contribuidores,
                 font=('Verdana', 7, 'italic'), 
                 fg=COR_PRIMARIA, 
                 bg=COR_FUNDO_PRINCIPAL).pack(pady=5)
        
    def executar_busca(self):
        termo = self.entry_busca.get()
        resultados = self.sistema.buscar_saberes(termo)
        
        if not resultados:
            messagebox.showinfo("Busca Vazia", f"Nenhum saber encontrado para '{termo}'.")
            return
            
        self.controller.mostrar_frame("TelaResultados", data=resultados)
        self.entry_busca.delete(0, tk.END)

    def abrir_contribuicao(self):
        self.controller.mostrar_frame("TelaContribuicao")


class TelaResultados(tk.Frame):
    def __init__(self, parent, controller, sistema):
        tk.Frame.__init__(self, parent, bg=COR_FUNDO_PRINCIPAL)
        self.controller = controller
        self.sistema = sistema
        self.resultados = [] 
        
        self.lbl_titulo = tk.Label(self, 
                                 text="RESULTADOS DA BUSCA", 
                                 font=FONTE_TITULO, 
                                 bg=COR_SECUNDARIA, 
                                 fg="white", 
                                 pady=10)
        self.lbl_titulo.pack(fill='x', padx=0, pady=(0, 10))

        self.listbox_resultados = tk.Listbox(self, 
                                             font=FONTE_TEXTO, 
                                             selectmode=tk.SINGLE, 
                                             relief=tk.GROOVE,
                                             height=15)
        self.listbox_resultados.pack(fill='both', padx=20, pady=10, expand=True) 
        self.listbox_resultados.bind('<<ListboxSelect>>', self.abrir_detalhes_do_titulo)

        tk.Button(self, 
                  text="VOLTAR PARA A BUSCA", 
                  command=lambda: controller.mostrar_frame("TelaBusca"), 
                  bg=COR_PRIMARIA, 
                  fg="white",
                  relief=tk.FLAT).pack(pady=10)

    def carregar_dados(self, resultados: List[SaberAncestral]):
        self.resultados = resultados
        self.listbox_resultados.delete(0, tk.END)
        self.lbl_titulo.config(text=f"{len(resultados)} SABER(ES) ENCONTRADO(S)")
        
        for saber in self.resultados:
            tipo = "Lenda" if isinstance(saber, NarrativaTradicional) else "Remédio"
            linha = f"[{tipo}] {saber.get_titulo()} - ({saber.get_comunidade()})"
            self.listbox_resultados.insert(tk.END, linha)
        
    def abrir_detalhes_do_titulo(self, event):
        selecionado = self.listbox_resultados.curselection()
        if not selecionado: return
        
        index = selecionado[0]
        saber_selecionado = self.resultados[index]
        
        self.controller.mostrar_frame("TelaDetalhes", data=saber_selecionado)


class TelaDetalhes(tk.Frame):
    def __init__(self, parent, controller, sistema):
        tk.Frame.__init__(self, parent, bg=COR_FUNDO_PRINCIPAL)
        self.controller = controller
        
        self.lbl_titulo = tk.Label(self, font=FONTE_TITULO, bg=COR_PRIMARIA, fg="white", pady=10)
        self.lbl_titulo.pack(fill='x', padx=0, pady=(0, 10))
        
        self.txt_detalhes = scrolledtext.ScrolledText(self, 
                                                      wrap=tk.WORD, 
                                                      font=FONTE_TEXTO, 
                                                      padx=10, 
                                                      pady=10, 
                                                      relief=tk.FLAT)
        self.txt_detalhes.pack(fill='both', padx=20, pady=10, expand=True) 
        self.txt_detalhes.config(state=tk.DISABLED)

        tk.Button(self, 
                  text="VOLTAR PARA A LISTA", 
                  command=lambda: controller.mostrar_frame("TelaResultados"), 
                  bg=COR_SECUNDARIA, 
                  fg="white").pack(pady=10)

    def carregar_dados(self, saber: SaberAncestral):
        self.lbl_titulo.config(text=saber.get_titulo())
        
        self.txt_detalhes.config(state=tk.NORMAL)
        self.txt_detalhes.delete('1.0', tk.END)
        self.txt_detalhes.insert(tk.END, saber.exibir_detalhes())
        self.txt_detalhes.config(state=tk.DISABLED)


class TelaContribuicao(tk.Frame):
    """Tela 4: Formulário de Contribuição. (Oculta campos para Remédio)"""
    def __init__(self, parent, controller, sistema):
        tk.Frame.__init__(self, parent, bg=COR_FUNDO_PRINCIPAL)
        self.controller = controller
        self.acervo_sistema = sistema
        
        tk.Label(self, text="ENVIE SUA CONTRIBUIÇÃO", font=FONTE_TITULO, bg=COR_SUCESSO, fg="white", pady=10).pack(fill='x', padx=0, pady=(0, 10))

        canvas = tk.Canvas(self, bg=COR_FUNDO_PRINCIPAL)
        canvas.pack(side="left", fill="both", expand=True)
        
        scrollbar = tk.Scrollbar(self, orient="vertical", command=canvas.yview)
        scrollbar.pack(side="right", fill="y")
        
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.bind('<Configure>', lambda e: canvas.configure(scrollregion = canvas.bbox("all")))

        frame_conteudo = tk.Frame(canvas, bg=COR_FUNDO_PRINCIPAL)
        canvas.create_window((0, 0), window=frame_conteudo, anchor="nw", width=700) 
        
        self.tipo_saber = tk.StringVar(value="Lenda") 
        self.tipo_saber.trace_add("write", self.alternar_campos) 

        frame_tipo = tk.Frame(frame_conteudo, bg=COR_FUNDO_PRINCIPAL)
        frame_tipo.pack(pady=5)
        tk.Radiobutton(frame_tipo, text="Lenda/História", variable=self.tipo_saber, value="Lenda", bg=COR_FUNDO_PRINCIPAL).pack(side='left', padx=10)
        tk.Radiobutton(frame_tipo, text="Receita de Remédio", variable=self.tipo_saber, value="Remedio", bg=COR_FUNDO_PRINCIPAL).pack(side='left', padx=10)

        # --- CAMPOS COMUNS E CONDICIONAIS ---
        
        # Frame para o Título (Sempre visível)
        self.frame_titulo = tk.Frame(frame_conteudo, bg=COR_FUNDO_PRINCIPAL)
        self.frame_titulo.pack(pady=5)
        tk.Label(self.frame_titulo, text="Título do Saber:", width=20, anchor='w', bg=COR_FUNDO_PRINCIPAL).grid(row=0, column=0, sticky='w')
        self.entry_titulo = tk.Entry(self.frame_titulo, width=40)
        self.entry_titulo.grid(row=0, column=1, sticky='ew')
        
        # Frame para Comunidade e Guardião (Condicional)
        self.frame_condicional = tk.Frame(frame_conteudo, bg=COR_FUNDO_PRINCIPAL)
        
        # Campos Condicionais (Comunidade)
        tk.Label(self.frame_condicional, text="Comunidade de Origem:", width=20, anchor='w', bg=COR_FUNDO_PRINCIPAL).grid(row=0, column=0, sticky='w')
        self.entry_comunidade = tk.Entry(self.frame_condicional, width=40)
        self.entry_comunidade.grid(row=0, column=1, sticky='ew')
        
        # Campos Condicionais (Guardião)
        tk.Label(self.frame_condicional, text="Guardião (Contribuinte):", width=20, anchor='w', bg=COR_FUNDO_PRINCIPAL).grid(row=1, column=0, sticky='w')
        self.entry_guardiao = tk.Entry(self.frame_condicional, width=40)
        self.entry_guardiao.grid(row=1, column=1, sticky='ew')
        
        # Frames para campos específicos (Lenda e Remédio)
        self.frame_lenda = tk.Frame(frame_conteudo, bg=COR_FUNDO_PRINCIPAL)
        self.frame_remedio = tk.Frame(frame_conteudo, bg=COR_FUNDO_PRINCIPAL)
        
        # Campos Específicos Lenda
        lenda_frame_interno = tk.Frame(self.frame_lenda, bg=COR_FUNDO_PRINCIPAL)
        lenda_frame_interno.pack(fill='x')
        tk.Label(lenda_frame_interno, text="Tipo de Lenda (Mito/Causo):", width=25, anchor='w', bg=COR_FUNDO_PRINCIPAL).pack(side='left')
        self.lenda_tipo = tk.Entry(lenda_frame_interno, width=25)
        self.lenda_tipo.pack(side='left', fill='x', expand=True)
        tk.Label(self.frame_lenda, text="História Completa:", anchor='w', bg=COR_FUNDO_PRINCIPAL).pack(fill='x', pady=(10, 2))
        self.lenda_historia = scrolledtext.ScrolledText(self.frame_lenda, height=10, wrap=tk.WORD, font=FONTE_TEXTO)
        self.lenda_historia.pack(fill='both', expand=True)

        # Campos Específicos Remédio
        tk.Label(self.frame_remedio, text="Plantas Usadas (separar por vírgula):", anchor='w', bg=COR_FUNDO_PRINCIPAL).pack(fill='x', pady=(0, 2))
        self.remedio_plantas = tk.Entry(self.frame_remedio, width=50)
        self.remedio_plantas.pack(fill='x', pady=(0, 10))
        tk.Label(self.frame_remedio, text="Modo de Preparo:", anchor='w', bg=COR_FUNDO_PRINCIPAL).pack(fill='x', pady=(0, 2))
        self.remedio_preparo = scrolledtext.ScrolledText(self.frame_remedio, height=5, wrap=tk.WORD, font=FONTE_TEXTO)
        self.remedio_preparo.pack(fill='x')

        self.alternar_campos() 

        # Botões
        frame_botoes_cont = tk.Frame(self, bg=COR_FUNDO_PRINCIPAL)
        frame_botoes_cont.pack(pady=15, padx=20, fill='x')

        tk.Button(frame_botoes_cont, 
                  text="ENVIAR CONTRIBUIÇÃO", 
                  command=self.enviar_dados, 
                  bg=COR_SUCESSO, 
                  fg="white", 
                  relief=tk.RAISED).pack(side='left', expand=True, fill='x', padx=5)

        tk.Button(frame_botoes_cont, 
                  text="CANCELAR", 
                  command=lambda: controller.mostrar_frame("TelaBusca"), 
                  bg=COR_SECUNDARIA, 
                  fg="white", 
                  relief=tk.RAISED).pack(side='left', expand=True, fill='x', padx=5)
        
        frame_conteudo.bind('<Configure>', lambda e: canvas.configure(scrollregion = canvas.bbox("all")))


    def alternar_campos(self, *args):
        """Alterna a exibição dos campos condicionais (Comunidade/Guardião)."""
        self.frame_lenda.pack_forget()
        self.frame_remedio.pack_forget()
        self.frame_condicional.pack_forget() 
        
        if self.tipo_saber.get() == "Lenda":
            self.frame_condicional.pack(pady=5)
            self.frame_lenda.pack(pady=5, fill='both', expand=True)
        else:
            self.frame_remedio.pack(pady=5, fill='both', expand=True)

    def enviar_dados(self):
        """Coleta dados, chama o POO e volta para a Busca."""
        titulo = self.entry_titulo.get().strip()
        tipo = self.tipo_saber.get()
        
        if not titulo: return messagebox.showerror("Erro de Campo", "O Título do Saber é obrigatório.")

        # --- Lógica de Registro ---
        if tipo == "Lenda":
            comunidade = self.entry_comunidade.get().strip()
            guardiao = self.entry_guardiao.get().strip()
            if not all([comunidade, guardiao]): return messagebox.showerror("Erro", "Comunidade e Guardião são obrigatórios para Lendas.")
            
            tipo_lenda = self.lenda_tipo.get().strip() or "Não Especificado"
            historia = self.lenda_historia.get("1.0", tk.END).strip()
            if not historia: return messagebox.showerror("Erro", "A narrativa deve conter a história completa.")
            
            resultado = self.acervo_sistema.registrar_nova_narrativa(titulo, comunidade, guardiao, tipo_lenda, historia)

        else: # Remedio
            comunidade = "Domínio Popular" 
            guardiao = "Contribuinte Anônimo"
            
            plantas = self.remedio_plantas.get().strip()
            preparo = self.remedio_preparo.get("1.0", tk.END).strip()
            if not plantas: return messagebox.showerror("Erro", "O remédio deve ter plantas usadas (ingredientes).")
            
            resultado = self.acervo_sistema.registrar_novo_remedio(titulo, comunidade, guardiao, plantas, preparo)

        messagebox.showinfo("Sucesso!", resultado)
        self.controller.mostrar_frame("TelaBusca")

# ==============================================================================
# INICIALIZAÇÃO DO PROGRAMA
# ==============================================================================

if __name__ == "__main__":
    acervo_sistema = AcervoDigital()
    root = tk.Tk()
    app = GerenciadorDeTelas(root, acervo_sistema)
    root.mainloop()