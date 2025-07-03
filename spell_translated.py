def patronus(msg):
    print(msg)

import sys


def cast_spell():
    if True:
        patronus("✨ A spark flies from your wand!")
        return
    else:
        patronus("💨 Nothing happens...")
        exit()


def countdown():
    patronus("🔮 Focusing magic energy...")
    for i in range(3, 0, -1):
        patronus(i)
    return


def main():
    countdown()
    cast_spell()


main()