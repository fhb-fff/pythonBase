import tkinter as tk
from tkinter import messagebox


class GomokuApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("五子棋 Gomoku")

        # Configurable parameters
        self.board_size = 15
        self.cell_size = 36
        self.margin = 30
        self.stone_radius = 14

        canvas_size = self.margin * 2 + self.cell_size * (self.board_size - 1)
        self.canvas = tk.Canvas(
            self.root,
            width=canvas_size,
            height=canvas_size,
            bg="#F5DEB3",
            highlightthickness=0,
        )
        self.canvas.grid(row=0, column=0, columnspan=3, padx=8, pady=8)

        # Buttons
        self.new_btn = tk.Button(self.root, text="新局(New)", command=self.new_game)
        self.new_btn.grid(row=1, column=0, sticky="ew", padx=8, pady=(0, 8))

        self.undo_btn = tk.Button(self.root, text="悔棋(Undo)", command=self.undo)
        self.undo_btn.grid(row=1, column=1, sticky="ew", padx=8, pady=(0, 8))

        self.turn_var = tk.StringVar()
        self.turn_label = tk.Label(self.root, textvariable=self.turn_var)
        self.turn_label.grid(row=1, column=2, sticky="ew", padx=8, pady=(0, 8))

        # Game state
        self.board = [
            [0 for _ in range(self.board_size)] for _ in range(self.board_size)
        ]  # 0 empty, 1 black, 2 white
        self.moves = []  # stack of (row, col)
        self.current_player = 1  # 1 black, 2 white
        self.game_over = False

        self._draw_board()
        self._update_turn_text()
        self.canvas.bind("<Button-1>", self._on_click)

    # UI drawing
    def _grid_to_xy(self, row: int, col: int) -> tuple[int, int]:
        x = self.margin + col * self.cell_size
        y = self.margin + row * self.cell_size
        return x, y

    def _draw_board(self) -> None:
        self.canvas.delete("all")
        # Grid lines
        for i in range(self.board_size):
            x0, y = self._grid_to_xy(i, 0)
            x1, _ = self._grid_to_xy(i, self.board_size - 1)
            self.canvas.create_line(x0, y, x1, y, fill="#333")

            x, y0 = self._grid_to_xy(0, i)
            _, y1 = self._grid_to_xy(self.board_size - 1, i)
            self.canvas.create_line(x, y0, x, y1, fill="#333")

        # Star points for aesthetics (typical five at 15x15)
        star_indices = [3, 7, 11] if self.board_size == 15 else []
        for r in star_indices:
            for c in star_indices:
                x, y = self._grid_to_xy(r, c)
                self.canvas.create_oval(
                    x - 3, y - 3, x + 3, y + 3, fill="#333", outline=""
                )

        # Stones
        for r in range(self.board_size):
            for c in range(self.board_size):
                if self.board[r][c] != 0:
                    self._draw_stone(r, c, self.board[r][c])

        # Last move marker
        if self.moves:
            r, c = self.moves[-1]
            x, y = self._grid_to_xy(r, c)
            self.canvas.create_rectangle(
                x - 6, y - 6, x + 6, y + 6, outline="#FF4136", width=2
            )

    def _draw_stone(self, row: int, col: int, player: int) -> None:
        x, y = self._grid_to_xy(row, col)
        r = self.stone_radius
        fill = "#111" if player == 1 else "#fff"
        outline = "#000" if player == 1 else "#444"
        self.canvas.create_oval(x - r, y - r, x + r, y + r, fill=fill, outline=outline)

    # Game logic
    def _on_click(self, event) -> None:
        if self.game_over:
            return
        col = round((event.x - self.margin) / self.cell_size)
        row = round((event.y - self.margin) / self.cell_size)
        if not (0 <= row < self.board_size and 0 <= col < self.board_size):
            return
        if self.board[row][col] != 0:
            return

        self.board[row][col] = self.current_player
        self.moves.append((row, col))
        self._draw_board()

        if self._check_win(row, col, self.current_player):
            self.game_over = True
            winner = "黑棋(Black)" if self.current_player == 1 else "白棋(White)"
            messagebox.showinfo("游戏结束", f"{winner} 获胜!")
            self._update_turn_text()
            return

        self.current_player = 2 if self.current_player == 1 else 1
        self._update_turn_text()

    def _update_turn_text(self) -> None:
        if self.game_over:
            if self.moves:
                last_player = self.board[self.moves[-1][0]][self.moves[-1][1]]
                text = f"胜者: {'黑棋' if last_player == 1 else '白棋'}"
            else:
                text = "已结束"
        else:
            text = f"轮到: {'黑棋' if self.current_player == 1 else '白棋'}"
        self.turn_var.set(text)

    def _count_direction(
        self, row: int, col: int, dr: int, dc: int, player: int
    ) -> int:
        count = 0
        r, c = row + dr, col + dc
        while (
            0 <= r < self.board_size
            and 0 <= c < self.board_size
            and self.board[r][c] == player
        ):
            count += 1
            r += dr
            c += dc
        return count

    def _check_win(self, row: int, col: int, player: int) -> bool:
        directions = [(1, 0), (0, 1), (1, 1), (1, -1)]
        for dr, dc in directions:
            total = 1
            total += self._count_direction(row, col, dr, dc, player)
            total += self._count_direction(row, col, -dr, -dc, player)
            if total >= 5:
                return True
        return False

    # Actions
    def new_game(self) -> None:
        self.board = [
            [0 for _ in range(self.board_size)] for _ in range(self.board_size)
        ]
        self.moves.clear()
        self.current_player = 1
        self.game_over = False
        self._draw_board()
        self._update_turn_text()

    def undo(self) -> None:
        if not self.moves or self.game_over and not self.moves:
            return
        if self.game_over:
            self.game_over = False
        row, col = self.moves.pop()
        self.board[row][col] = 0
        self.current_player = 2 if self.current_player == 1 else 1
        self._draw_board()
        self._update_turn_text()


def main() -> None:
    root = tk.Tk()
    app = GomokuApp(root)
    root.resizable(False, False)
    root.mainloop()


if __name__ == "__main__":
    main()
