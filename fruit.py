import cv2
import numpy as np
import random
import tkinter as tk

root = tk.Tk()
WIDTH = root.winfo_screenwidth()
HEIGHT = root.winfo_screenheight()
root.destroy()

background = cv2.imread(
    r"C:\Users\jayadharshini\Downloads\377810311.jpg"
)

basket_img = cv2.imread(
    r"C:\Users\jayadharshini\Downloads\OIP (3).jpeg"
)

apple = cv2.imread(
    r"C:\Users\jayadharshini\Downloads\OIP.jpeg"
)

banana = cv2.imread(
    r"C:\Users\jayadharshini\Downloads\OIP (1).jpeg"
)

grapes = cv2.imread(
    r"C:\Users\jayadharshini\Downloads\OIP (2).jpeg"
)

bomb = cv2.imread(
    r"C:\Users\jayadharshini\Downloads\bomb-ball-game-asset-2d-icon-transparent-background-png.webp"
)

background = cv2.resize(background, (WIDTH, HEIGHT))

basket_width = 120
basket_height = 80

basket_img = cv2.resize(basket_img, (basket_width, basket_height))

apple = cv2.resize(apple, (50, 50))
banana = cv2.resize(banana, (50, 50))
grapes = cv2.resize(grapes, (50, 50))
bomb = cv2.resize(bomb, (50, 50))

basket_x = WIDTH // 2 - basket_width // 2
basket_speed = 30

score = 0
lives = 3

fruit_types = [
    {"name": "Apple", "img": apple, "points": 1},
    {"name": "Banana", "img": banana, "points": 2},
    {"name": "Grapes", "img": grapes, "points": 3},
    {"name": "Bomb", "img": bomb, "points": -1}
]

fruits = []

for _ in range(5):
    fruits.append({
        "type": random.choice(fruit_types),
        "x": random.randint(50, WIDTH - 100),
        "y": random.randint(-500, 0),
        "speed": random.randint(4, 8)
    })

# Full Screen Window
cv2.namedWindow("Fruit Catcher", cv2.WND_PROP_FULLSCREEN)

cv2.setWindowProperty(
    "Fruit Catcher",
    cv2.WND_PROP_FULLSCREEN,
    cv2.WINDOW_FULLSCREEN
)

while True:

    game = background.copy()

    basket_x = max(0, basket_x)
    basket_x = min(WIDTH - basket_width, basket_x)

    y1 = HEIGHT - basket_height
    y2 = HEIGHT

    game[y1:y2,
         basket_x:basket_x + basket_width] = basket_img

    for fruit in fruits:

        fruit["y"] += fruit["speed"]

        fx = fruit["x"]
        fy = int(fruit["y"])

        img = fruit["type"]["img"]

        if (
            fy >= 0 and
            fy + 50 <= HEIGHT and
            fx >= 0 and
            fx + 50 <= WIDTH
        ):
            game[fy:fy+50, fx:fx+50] = img


        if fy + 50 >= HEIGHT - basket_height:

            fruit_center = fx + 25

            if basket_x <= fruit_center <= basket_x + basket_width:

                if fruit["type"]["name"] == "Bomb":
                    lives -= 1
                else:
                    score += fruit["type"]["points"]

            fruit["type"] = random.choice(fruit_types)
            fruit["x"] = random.randint(50, WIDTH - 100)
            fruit["y"] = random.randint(-300, -50)

    level = score // 10 + 1

    for fruit in fruits:
        fruit["speed"] = 4 + level

    cv2.putText(
        game,
        f"Score: {score}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    cv2.putText(
        game,
        f"Lives: {lives}",
        (650, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    cv2.putText(
        game,
        f"Level: {level}",
        (350, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    if lives <= 0:

        cv2.putText(
            game,
            "GAME OVER",
            (180, 300),
            cv2.FONT_HERSHEY_SIMPLEX,
            2,
            (0, 0, 255),
            4
        )

        cv2.imshow("Fruit Catcher", game)
        cv2.waitKey(3000)
        break

    cv2.imshow("Fruit Catcher", game)

    key = cv2.waitKeyEx(20)

    if key == 2424832:
        basket_x -= basket_speed

    elif key == 2555904:
        basket_x += basket_speed

    elif key == ord('q'):
        break

cv2.destroyAllWindows()