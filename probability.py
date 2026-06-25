import random
def pick_ball_experiment():
    balls = ['Blue', 'Red', 'Green']

    probability_red = balls.count('Red') / len(balls)
    print("Theoretical Probability of picking a red balls:  ", probability_red)

    red_count = 0
    total_trials = 10
    
    print("\nResult of 10 picks:")
    for i in range(total_trials):
        result = random.choice(balls)
        print(f"Pick {i+1}: {result}")

        if result == 'Red':
            red_count += 1
    
    experimental_probability = red_count / total_trials
    print("\n Numbers of red balls Picked: ", red_count)
    print("Experimental Probability of red ball:", experimental_probability)
pick_ball_experiment()