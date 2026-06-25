import random
def card_draw_exp():
    deck = ['Heart', 'Diamond', 'Club', 'Spade']
    total_draws = 12
    heart_count = 0
    
    print("Drawing cards 12 times\n")

    for i in range(total_draws):
        cards = random.choice(deck)
        print(f"Draws{i + 1 }: {cards}")

        if cards == "Heart":
            heart_count += 1
    
    theo_prob = 1 / 4
    exp_prob = heart_count / total_draws
    
    print("\nTheo prob of hearts: ", theo_prob)
    print("num fo heart draws", heart_count)
    print("Exp prob", exp_prob)

card_draw_exp()


    