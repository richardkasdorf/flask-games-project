import random

def check_winner(board, player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Linhas
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Colunas
        [0, 4, 8], [2, 4, 6]  # Diagonais
    ]
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == player:
            return True
    return False

def check_draw(board):
    return all(cell != '' for cell in board) and not check_winner(board, 'X') and not check_winner(board, 'O')

def get_difficult_move(board):
    print(f"Difficult move: board={board}")  # Log essencial
    # Regra 1: Joga no centro se disponível
    if board[4] == '':
        print("Difficult: Escolhendo centro (4)")
        return 4
    
    # Regra 2: Bloqueia vitória iminente do jogador
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]
    for condition in win_conditions:
        cells = [board[i] for i in condition]
        if cells.count('X') == 2 and cells.count('') == 1:
            move = condition[cells.index('')]
            print(f"Difficult: Bloqueando vitória em {move}")
            return move
    
    # Regra 3: Aproveita vitória da IA
    for condition in win_conditions:
        cells = [board[i] for i in condition]
        if cells.count('O') == 2 and cells.count('') == 1:
            move = condition[cells.index('')]
            print(f"Difficult: Vencendo em {move}")
            return move
    
    # Regra 4: Se jogador joga em canto, responde no canto oposto
    corners = {0: 8, 2: 6, 6: 2, 8: 0}
    for corner, opposite in corners.items():
        if board[corner] == 'X' and board[opposite] == '':
            print(f"Difficult: Respondendo canto {corner} com oposto {opposite}")
            return opposite
    
    # Regra 5: Se jogador joga no centro, escolhe canto aleatório
    if board[4] == 'X':
        empty_corners = [i for i in [0, 2, 6, 8] if board[i] == '']
        if empty_corners:
            move = random.choice(empty_corners)
            print(f"Difficult: Centro ocupado, escolhendo canto {move}")
            return move
    
    # Fallback: Escolhe uma célula vazia aleatoriamente (não deve chegar aqui)
    empty_cells = [i for i in range(9) if board[i] == '']
    if empty_cells:
        move = random.choice(empty_cells)
        print(f"Difficult: Fallback aleatório em {move}")
        return move
    return -1

def find_best_move(board, difficulty='hard'):
    print(f"find_best_move: difficulty={difficulty}, board={board}")  # Log essencial
    if difficulty == 'easy':
        empty_cells = [i for i in range(9) if board[i] == '']
        if empty_cells:
            move = random.choice(empty_cells)
            print(f"Easy: Escolhendo aleatoriamente {move}")
            return move
        return -1
    else:  # difficult
        return get_difficult_move(board)