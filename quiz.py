#dictionsry that stores the questions and answers
#have a variable that tracks the score of each player
#loop through the dictionary using key value pairs
#display each question to the user and allow them to answer
#tell them if they are right or wrong
#show the final result when the quiz is completed

quiz= {
    "question1": {
        "Question":"What is the capital of Uganda?",
        "answer": "Kampala"
    },
    
    "question2": {
        "Question": "What is the capital of Kenya?",
        "answer": "Nairobi"
    },
    
    "question3": {
        "Question": "What is the capital of Tanzania?",
        "answer": "Dodoma"
    },
    
    "question4": {
        "Question": "What is the capital of Rwanda?",
        "answer": "Kigali"
    }
}

score = 0

for key, value in quiz.items():
    print(value['Question'])
    answer = input('Answer? ')
    
    if answer.lower() == value['answer'].lower():
        print('Correct')
        score = score +1
        print("Your score is:" + str(score))
        print("")
        print("")
    
    else:
        print('Wrong!')
        print("The answer is : "+ value['answer'])
        print("Your score is: "+ str(score))
        print("")
        print("")
        
print("You got " + str(score)+ " questions out of 4 questions correctly")
print("Your percentage is "+ str(score/4 *100)+ "% ")
print("")
print("")