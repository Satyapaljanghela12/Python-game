import random
import tkinter as tk

SIZE = 20      # cell size in pixels
CELLS = 20     # grid is CELLS x CELLS
SPEED = 120    # ms per move

root = tk.Tk()
root.title("Snake")
canvas = tk.Canvas(root, width=SIZE * CELLS, height=SIZE * CELLS, bg="black")
canvas.pack()

snake = [(5, 10), (4, 10), (3, 10)]
direction = (1, 0)
food = (10, 10)
score = 0


def new_food():
    while True:
        pos = (random.randrange(CELLS), random.randrange(CELLS))
        if pos not in snake:
            return pos


def on_key(event):
    global direction
    moves = {"Up": (0, -1), "Down": (0, 1), "Left": (-1, 0), "Right": (1, 0)}
    new = moves.get(event.keysym)
    # ignore reversing straight into yourself
    if new and (new[0] != -direction[0] or new[1] != -direction[1]):
        direction = new


def draw():
    canvas.delete("all")
    x, y = food
    canvas.create_oval(x * SIZE, y * SIZE, (x + 1) * SIZE, (y + 1) * SIZE, fill="red")
    for x, y in snake:
        canvas.create_rectangle(x * SIZE, y * SIZE, (x + 1) * SIZE, (y + 1) * SIZE, fill="lime")
    canvas.create_text(5, 5, anchor="nw", fill="white", text=f"Score: {score}")


def step():
    global food, score
    head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

    # hit wall or self -> game over
    if not (0 <= head[0] < CELLS and 0 <= head[1] < CELLS) or head in snake:
        canvas.create_text(SIZE * CELLS // 2, SIZE * CELLS // 2,
                           fill="white", font=("Arial", 24), text="Game Over")
        return

    snake.insert(0, head)
    if head == food:
        score += 1
        food = new_food()
    else:
        snake.pop()

    draw()
    root.after(SPEED, step)


root.bind("<Key>", on_key)
draw()
root.after(SPEED, step)
root.mainloop()
