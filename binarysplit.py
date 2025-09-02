#define a function that generates a list and target parameters
#multiple variables like start, middle, end, steps
#recursions or while loop  ---> this has to be updated manually
#increase the steps each time a split is done
#conditions to track the target position


def binary_search(list,element):
    start = 0
    middle = 0
    steps = 0
    end = len(list) 
    
    while (start <= end):
        print("Step", steps, ":", str(list[start:end+1])) #visualization of the step counter a[x:y]
        
        steps = steps+1  #increment the steps counter-->
        middle = (start + end) //2
        
        if element == list[middle]:
            return middle  #target found
        elif element < list[middle]:
            end = middle-1 #discards the element on the right
        else:
            start = middle+1 #discards the element on the left
    return -1 #target not found

my_list = [1,2,3,4,5,6,7,8,9]
target = 4
binary_search(my_list, target)
        
    