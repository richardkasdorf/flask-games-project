import chess
import random
from flask import session

class ChessGame:
    def __init__(self):
        self.reset()

    def reset(self):
        self.board = chess.Board()
        self.player_is_white = True  # Você joga de brancas

    def get_fen(self):
        return self.board.fen()

    def is_player_turn(self):
        return self.board.turn == chess.WHITE if self.player_is_white else self.board.turn == chess.BLACK

    def make_player_move(self, move_uci):
        if not self.is_player_turn():
            return False, "Não é sua vez!", self.get_fen()

        try:
            move = chess.Move.from_uci(move_uci)
            if move in self.board.legal_moves:
                self.board.push(move)
                return True, "Jogada válida", self.get_fen()
            else:
                return False, "Jogada inválida", self.get_fen()
        except:
            return False, "Erro na jogada", self.get_fen()

    def make_ai_move(self, difficulty="easy"):
        if difficulty == "easy":
            moves = list(self.board.legal_moves)
            if moves:
                move = random.choice(moves)
                self.board.push(move)
                return True, self.get_fen()
        return False, self.get_fen()

# Funções para usar com Flask session
def get_game():
    if 'chess_game' not in session:
        session['chess_game'] = ChessGame().__dict__
    return session['chess_game']

def save_game(game_obj):
    session['chess_game'] = game_obj.__dict__