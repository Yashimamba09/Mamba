import random

dice_one = [1,2,3,4,5,6,7,8,9,10,11,12]
dice_two = [1,2,3,4,5,6,7,8,9,10,11,12]
lose_dice = [2,3,12]
win_dice = [7,11]
dice_oneran = random.choice(dice_one)
dice_tworan = random.choice(dice_two)
dice_total = dice_oneran + dice_tworan
print(dice_total)



if dice_total == lose_dice:
    print("You lose")
else: print("Roll again")



if dice_total == win_dice: 
    print("You win")
