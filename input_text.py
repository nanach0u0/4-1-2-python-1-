import random


answer = random.randint(1, 100)
tries = 0

print("1〜100の数字当てゲームへようこそ！")
print("私が決めた数字を当ててください。")

while True:
    guess_text = input("数字を入力してください（1〜100）: ")
    
    if not guess_text.isdigit():
        print("ヒント: 数字を入力してください。")
        continue

    guess = int(guess_text)

    if guess < 1 or guess > 100:
        print("ヒント: 1〜100の範囲で入力してください。")
        continue

    tries += 1

    if guess < answer:
        print("ヒント: もっと大きい数字です。")
    elif guess > answer:
        print("ヒント: もっと小さい数字です。")
    else:
        print(f"正解！ {tries}回で当てました。")
        print("回数が少ないほど強いです。")
        break
