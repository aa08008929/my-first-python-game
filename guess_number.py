import random

secret_number = random.randint(1, 100)
print("歡迎來到我的 GitHub 第一個 Python 程式！")

while True:
    try:
        guess = int(input("請猜一個 1-100 的數字: "))
        if guess < secret_number:
            print("太小了！")
        elif guess > secret_number:
            print("太大了！")
        else:
            print("🎉 恭喜猜對了！")
            break
    except ValueError:
        print("請輸入有效的數字喔！")
