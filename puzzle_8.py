
GOAL_STATE = [1, 2, 3,
              4, 5, 6,
              7, 8, 0]


class SimpleReflexAgent:
    def __init__(self):
        pass

    def get_possible_moves(self, empty_index):
        moves = []

        row = empty_index // 3
        col = empty_index % 3

        if row > 0:
            moves.append("UP")
        if row < 2:
            moves.append("DOWN")
        if col > 0:
            moves.append("LEFT")
        if col < 2:
            moves.append("RIGHT")

        return moves

    def apply_move(self, board, move):
        new_board = board[:]
        empty = new_board.index(0)

        target = empty

        if move == "UP":
            target = empty - 3
        elif move == "DOWN":
            target = empty + 3
        elif move == "LEFT":
            target = empty - 1
        elif move == "RIGHT":
            target = empty + 1

        # Hoán đổi ô trống
        new_board[empty], new_board[target] = (
            new_board[target],
            new_board[empty],
        )

        return new_board

    def heuristic(self, board):
        """
        Đếm số ô đúng vị trí
        """
        score = 0
        for i in range(9):
            if board[i] == GOAL_STATE[i]:
                score += 1
        return score

    def choose_best_move(self, board):
        empty = board.index(0)

        possible_moves = self.get_possible_moves(empty)

        best_move = None
        best_score = -1

        for move in possible_moves:
            temp_board = self.apply_move(board, move)

            score = self.heuristic(temp_board)

            if score > best_score:
                best_score = score
                best_move = move

        return best_move

    def solve(self, board, max_steps=50):
        current = board[:]

        print("Bàn cờ ban đầu:")
        self.print_board(current)

        step = 0

        while current != GOAL_STATE and step < max_steps:
            move = self.choose_best_move(current)

            current = self.apply_move(current, move)

            step += 1

            print(f"\nBước {step}: {move}")
            self.print_board(current)

        if current == GOAL_STATE:
            print("\nĐã hoàn thành bàn cờ!")
        else:
            print("\nKhông tìm được lời giải.")

    def print_board(self, board):
        for i in range(0, 9, 3):
            print(board[i:i+3])


board = [1, 2, 3,
         5, 6, 4,
         8, 7, 0]

agent = SimpleReflexAgent()
agent.solve(board)