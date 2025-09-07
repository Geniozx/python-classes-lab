class Game:
    def __init__(self):
        # Game state
        self.turn = 'X'
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }

    # ---------------- Rendering ----------------
    def print_board(self):
        b = self.board
        print(f"""
        A   B   C
    1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
        ----------
    2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
        ----------
    3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)

    def print_message(self):
        if self.tie:
            print("🤝 Tie game!")
        elif self.winner:
            print(f"🏆 Player {self.winner} wins the game!")
        else:
            print(f"It's player {self.turn}'s turn!")

    def render(self):
        self.print_board()
        self.print_message()

    # ---------------- Player Input ----------------
    def get_move(self):
        valid_moves = self.board.keys()
        while True:
            move = input(f"It's player {self.turn}'s turn. Enter a valid move (example: A1): ").lower()
            if move not in valid_moves:
                print("❌ Invalid move format. Try again (example: A1).")
                continue
            if self.board[move] is not None:
                print("❌ That space is already taken. Choose another one.")
                continue
            return move

    def place_piece(self, move):
        self.board[move] = self.turn

    # ---------------- Game Logic ----------------
    def check_winner(self):
        b = self.board
        winning_combinations = [
            ['a1','b1','c1'], ['a2','b2','c2'], ['a3','b3','c3'],  # rows
            ['a1','a2','a3'], ['b1','b2','b3'], ['c1','c2','c3'],  # columns
            ['a1','b2','c3'], ['a3','b2','c1']                     # diagonals
        ]
        for combo in winning_combinations:
            if b[combo[0]] and b[combo[0]] == b[combo[1]] == b[combo[2]]:
                self.winner = self.turn
                return True
        return False

    def check_for_tie(self):
        if all(value is not None for value in self.board.values()) and not self.winner:
            self.tie = True
            return True
        return False

    def switch_turn(self):
        self.turn = 'O' if self.turn == 'X' else 'X'

    # ---------------- Gameplay Loop ----------------
    def play_game(self):
        print("🎮 Welcome to Tic-Tac-Toe! Get ready to play! 🎮")
        self.render()

        while not self.winner and not self.tie:
            move = self.get_move()
            self.place_piece(move)

            if self.check_winner() or self.check_for_tie():
                self.render()
                break

            self.switch_turn()
            self.render()

        # Final game state
        if self.winner:
            print(f"🏆 Player {self.winner} wins the game!")
        else:
            print("🤝 The game ended in a tie!")

# ---------------- Run the Game ----------------
if __name__ == "__main__":
    game_instance = Game()
    game_instance.play_game()
