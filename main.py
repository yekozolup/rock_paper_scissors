import random # імпортуємо модуль для формування випадкових значень
import time

VARIANTS = ["r", "p", "s"]

print("Вітаємо у грі Камінь, ножиці, папір (КНП)!\nПеред початком гри введіть свій нікнейм")
# авторизація
nickname = input("Nickname: ")
# інструкція до гри
print("="*50)
print(f"{nickname}, чи знайомі ви з правилами гри в КНП?")
answer = input("Y/N: ").lower()
if answer == "y":
    print("Тоді розпочнемо...")
else:
    print("Твоя задача першому обрати один із варіантів: \nкамінь (ввести літеру R); \nножиці (ввести літеру S); \nпапір (ввести літеру P).")
    print("Після цього, комп'ютер зробить свій вибір. В залежності від ваших виборів буде визначено переможця.")
    print("Переможні комбінації: \nпапір накриває камінь (P -> R); \nножиці ріжуть папір (S -> P); \nкамінь ламає ножиці (R -> S)")
print("="*50)
game = True
while game:
    player_choice = input(f"{nickname}, обери R / P / S: ").lower()
    comp_choice = VARIANTS[random.randint(0,2)]
    print(f"Комп'ютер обрав [{comp_choice}]")

    # відлік
    for i in range(3, 0, -1):
        print(i, end=" ")
        time.sleep(1)
    print(". . .")

    if player_choice == "r":
        if comp_choice == "s":
            print("Ви перемогли!")
        elif comp_choice == "p":
            print("Ви програли!")
        else:
            print("Нічия!")
    elif player_choice == "s":
        if comp_choice == "p":
            print("Ви перемогли!")
        elif comp_choice == "r":
            print("Ви програли!")
        else:
            print("Нічия!")
    else:
        if comp_choice == "r":
            print("Ви перемогли!")
        elif comp_choice == "s":
            print("Ви програли!")
        else:
            print("Нічия!")
    print("=" * 50)
    print(f"{nickname}, чи хотіли б ви зіграти ще?")
    answer = input("Y/N: ").lower()
    if answer == "n":
        game = False
print("=" * 50)
print(f"{nickname}, дякую за гру! Повретайся ще!")