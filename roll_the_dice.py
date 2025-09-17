import random
import matplotlib.pyplot as plt #To generate graph each time code is run.

NUM_DICE_SIDES = 6
NUM_DICE = 3

MAX_ROLLS = 2160
MIN_ROLLS = 216

def get_integer(prompt, upper, lower): #Both upper and lower limits are inclusive
        got_integer = False
        while not got_integer:
                integer_str = input(prompt)
                try:
                        integer = int(integer_str)
                        if lower <= integer <= upper:
                                got_integer = True
                        else:
                                print(f"Integer must be between {lower} and {upper} (inclusive).")
                except:
                        print("Invalid input.")
        return integer
        
def write_tosses(file_name):
        tosses = open(file_name, "w")
        for toss in range(num_tosses):
            toss_result = toss_dice(NUM_DICE, NUM_DICE_SIDES)
            tosses.write(str(toss_result) + "\n")
        tosses.close()
           
def toss_dice(num_dice, num_dice_sides):
    roll_total = 0
    #can just do random.randint(3, 18), but this is more similar to rolling three dice and will yield more similar results
    for die in range(num_dice):
        roll = random.randint(1, num_dice_sides)
        roll_total += roll
    return roll_total

def record_results(file_name):
    tosses = open(file_name, "r")
    frequencies = [0] * (NUM_DICE * NUM_DICE_SIDES - (NUM_DICE - 1))#to ensure that frequencies has right number of elements regardless of number of dice or faces. In this case, there are 16 elements.
    total = 0
    for toss_str in tosses:
        toss_result = int(toss_str)
        frequencies[toss_result - NUM_DICE] += 1
        total += toss_result
    tosses.close()
    return frequencies, total

def print_frequency_chart(frequencies):
    print("Toss result\tCount")
    for index in range(len(frequencies)):
        print(f"\t{index + 3}\t{frequencies[index]}")
        
def print_all_instances(list_name, to_find, value_description):
    instances = []
    for index in range(len(list_name)):
        value = list_name[index]
        if value == to_find:
            instances.append(index + NUM_DICE)

    if len(instances) > 1:
        grammar = "rolls are"
    else:
        grammar = "roll is"
    print(f"The {value_description} {grammar} {instances[0]}", end = "")
    if len(instances) > 1:
        for item in instances[1:-1:]:
            print(f",{item}", end = "")
        print(f" and {instances[-1]}", end = "")
    print(".")#so it is grammatically correct for any number of instances
    
def print_avg(total, num_tosses):
    average = total/num_tosses
    print(f"The average number tossed is {average : .3f}.")#rounded so it looks nice

def plot_frequencies(frequencies, num_tosses):
    left_edges = [i  for i in range(NUM_DICE, NUM_DICE * NUM_DICE_SIDES + 1)]
    plt.bar(left_edges, frequencies)
    plt.title("Dice Rolls Count")
    plt.xlabel("Roll Results")
    plt.ylabel("Frequency")
    for index in range(len(frequencies)):
        plt.text(left_edges[index], frequencies[index], frequencies[index], ha = 'center')
    plt.show()
    


tosses_file = input("Enter the name of the file to use: ")

num_tosses = get_integer("Enter the number of times dice should be tossed: ", MAX_ROLLS, MIN_ROLLS)

if num_tosses is None:
    print("Invalid input. Program cannot be executed.")

else:
    done = False
    while not done:
        try:
            write_tosses(tosses_file)
            done = True
        except Exception as exc:
            print(exc)
            print("Please try again.")
            tosses_file = input("Enter the name of the file to use: ")

    frequencies, rolls_total = record_results(tosses_file)

    print_frequency_chart(frequencies)

    print_all_instances(frequencies, max(frequencies), "most frequent")
    print_all_instances(frequencies, min(frequencies), "least frequent")

    print_avg(rolls_total, num_tosses)

    plot_frequencies(frequencies, num_tosses)







    
