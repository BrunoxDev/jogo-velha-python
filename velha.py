tab = [" "] * 9
def venceu(t, j): return any(all(t[i] == j for i in linha) for linha in
    [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)])
def minimax(t, vez_pc, alfa=-99, beta=99):
    if venceu(t, "O"): return 10
    if venceu(t, "X"): return -10
    livres = [i for i, c in enumerate(t) if c == " "]
    if not livres: return 0
    melhor = -99 if vez_pc else 99
    for i in livres:
        t[i] = "O" if vez_pc else "X"
        valor = minimax(t, not vez_pc, alfa, beta); t[i] = " "
        if vez_pc: melhor = max(melhor, valor); alfa = max(alfa, valor)
        else: melhor = min(melhor, valor); beta = min(beta, valor)
        if beta <= alfa: break
    return melhor
def jogada_pc():
    melhor, pos = -99, None
    for i, c in enumerate(tab):
        if c == " ":
            tab[i] = "O"; valor = minimax(tab, False); tab[i] = " "
            if valor > melhor: melhor, pos = valor, i
    tab[pos] = "O"
def mostrar(): print("\n".join(" | ".join(tab[i:i+3]) for i in (0,3,6)))
while True:
    mostrar()
    if venceu(tab, "O"): print("Computador venceu!"); break
    if " " not in tab: print("Empate!"); break
    pos = int(input("Sua posição (1-9): ")) - 1
    if tab[pos] != " ": print("Ocupada!"); continue
    tab[pos] = "X"
    if venceu(tab, "X"): mostrar(); print("Você venceu!"); break
    if " " in tab: jogada_pc()
