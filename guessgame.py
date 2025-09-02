#guess game for the computer to guess the number am thinking between 1 -100
#def function for the guess position
#multiple variables start, end , steps , middle
#recursion or while loop
#increase the steps each time a split is done
#condition to track the target position

import random
def guess_game(list,element):
    start = 0
    end = len(list)-1
    middle = 0
    steps = 0
    
    print("step",steps, ":", str(list[start:end+1]))
    steps = steps+1
    middle = (start+end) //2
    
    while (start <= end ):
        if element == list[middle]:
            return middle  #target found
        elif element < list[middle]:
            end = middle-1 #discards the elements on the right
        else:
            start = middle+1   #discards the element on the left
    return -1
my_list =random.randint [1,100]
target = 6
guess_game(my_list,target)