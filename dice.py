import random

def dice_roll_exp():
    total_rolls = 10
    six_count = 0

    print("Rolling of Dice: ")
    for i in range(total_rolls):
        roll = random.randint(1, 6)
        print(f"Roll {i + 1}: {roll}")

        if roll == 6:
            six_count += 1
            
    theo_prob = 1 / 6
    exp_prob = six_count / total_rolls
    print("\nTheoretical prob of getting 6 is : ", theo_prob)
    print("\nno of 6: ", six_count)
    print("\nexp prob:  : ", exp_prob)

dice_roll_exp()
