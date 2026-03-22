# import modules necessary for the snake game
import random   #مكتبة القيم العشوائية 
import tkinter as tk   #مكتبة إنشاء واجهات المستخدم
from tkinter import messagebox

#set game window dimensions
screen_width = 800
screen_height = 600
block_size = 20

#create the game window
window = tk.Tk()
window.title("Snake Game")
window.resizable(False, False)

#create canvas for drawing
canvas = tk.Canvas(window, bg="black", width=screen_width, height=screen_height)
canvas.pack()

#set the x,y coordinates for the snake's initial position of the snake head
snk_x = (screen_width // 4) // block_size * block_size
snk_y = (screen_height // 2) // block_size * block_size

#define the initial positions of the snake's body segments
snake = [
    [snk_y, snk_x],      # راس الثعبان
    [snk_y, snk_x-block_size],  # بطن الثعبان
    [snk_y, snk_x-2*block_size]  # ذيل الثعبان
]

#create the food in the middle of window 
food = [screen_height // 2 // block_size * block_size, 
        screen_width // 2 // block_size * block_size]

#set the initial movement direction of the snake to right
direction = 'Right'
change_to = direction

#game state
game_over = False

def change_direction(new_direction):
    """Change snake direction"""
    global direction, change_to
    change_to = new_direction

#bind keyboard keys
window.bind('<Up>', lambda e: change_direction('Up'))
window.bind('<Down>', lambda e: change_direction('Down'))
window.bind('<Left>', lambda e: change_direction('Left'))
window.bind('<Right>', lambda e: change_direction('Right'))
window.bind('<w>', lambda e: change_direction('Up'))
window.bind('<s>', lambda e: change_direction('Down'))
window.bind('<a>', lambda e: change_direction('Left'))
window.bind('<d>', lambda e: change_direction('Right'))

def game_loop():
    """Main game loop"""
    global direction, change_to, snake, food, game_over
    
    if game_over:
        return
    
    #prevent the snake from moving in the opposite direction
    if change_to == 'Up' and direction != 'Down':
        direction = 'Up'
    if change_to == 'Down' and direction != 'Up':
        direction = 'Down'
    if change_to == 'Left' and direction != 'Right':
        direction = 'Left'
    if change_to == 'Right' and direction != 'Left':
        direction = 'Right'
    
    #determine the new head position based on the current direction
    new_head = [snake[0][0], snake[0][1]]
    
    if direction == 'Up':
        new_head[0] -= block_size
    if direction == 'Down':
        new_head[0] += block_size
    if direction == 'Left':
        new_head[1] -= block_size
    if direction == 'Right':
        new_head[1] += block_size
    
    #insert the new head at the beginning of the snake list
    snake.insert(0, new_head)
    
    #check if the snake has eaten the food
    if (snake[0][0] == food[0] and snake[0][1] == food[1]):
        #generate new food at a random position not occupied by the snake
        food_found = False
        while not food_found:
            new_food = [
                random.randint(block_size, screen_height - block_size) // block_size * block_size,
                random.randint(block_size, screen_width - block_size) // block_size * block_size
            ]
            if new_food not in snake:
                food = new_food
                food_found = True
    else:
        #remove the last segment of the snake's body
        snake.pop()
    
    #check if the snake has collided with the wall or itself
    if (snake[0][0] < 0 or snake[0][0] >= screen_height or
        snake[0][1] < 0 or snake[0][1] >= screen_width or
        snake[0] in snake[1:]):
        game_over = True
        messagebox.showinfo("Game Over", "لعبة انتهت! اضغط OK للخروج")
        window.quit()
        return
    
    #clear the canvas
    canvas.delete("all")
    
    #draw the snake
    for segment in snake:
        canvas.create_rectangle(segment[1], segment[0], 
                                segment[1] + block_size, segment[0] + block_size,
                                fill="green", outline="darkgreen")
    
    #draw the food
    canvas.create_oval(food[1], food[0], 
                            food[1] + block_size, food[0] + block_size,
                            fill="red", outline="darkred")
    
    #schedule next game loop iteration
    window.after(100, game_loop)

#start the game loop
game_loop()

#start the tkinter main loop
window.mainloop()
