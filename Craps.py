import random

dice_one = [1,2,3,4,5,6,]
dice_two = [1,2,3,4,5,6,]
lose_dice = [2,3,12]
win_dice = [7,11]
dice_oneran = random.choice(dice_one)
dice_tworan = random.choice(dice_two)
dice_total = dice_oneran + dice_tworan
print(dice_total)



if dice_total in lose_dice:
    print("You lose")
elif dice_total in win_dice:
    print("You win")


dice_one = [1,2,3,4,5,6,]
dice_two = [1,2,3,4,5,6,]
lose_dice = [2,3,12]
win_dice = [7,11]
dice_oneran = random.choice(dice_one)
dice_tworan = random.choice(dice_two)
dice_total = dice_oneran + dice_tworan