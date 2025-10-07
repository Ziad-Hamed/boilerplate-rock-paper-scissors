# The example function below keeps track of the opponent's history and 
# plays whatever the opponent played two plays ago. 
# It is not a very good player so you will need to change the code to pass the challenge.
import random
'''
Hint: To defeat all four opponents, 
your program may need to have multiple strategies that change depending on the plays of the opponent.
'''
response_model={}
my_history=[]
moves_dict={}
def player(prev_play, opponent_history=[]):
    
    opponent_history.append(prev_play)
    guess = "R"
    counter_move = {"R": "P", "P": "S", "S": "R"}

    if len(my_history) >= 2 and prev_play:
        key = ''.join(my_history[-2:])
        if key not in response_model:
            response_model[key] = {'R':0, 'P':0, 'S':0}
        response_model[key][prev_play] += 1
    
        if key in response_model and sum(response_model[key].values()) >= 10:
            prediction = max(response_model[key], key=response_model[key].get)
            guess = counter_move[prediction]
    
    if len(opponent_history) >= 4:
        last4moves = ''.join(opponent_history[-4:])
        moves_dict[last4moves] = moves_dict.get(last4moves, 0) + 1
        last3moves = ''.join(opponent_history[-3:])
        possible_sequence = {k: v for k, v in moves_dict.items() if k.startswith(last3moves)}
        if possible_sequence:
            max_key = max(possible_sequence, key=possible_sequence.get)
            prediction = max_key[-1]
            guess = counter_move[prediction]


    my_history.append(guess)
    return guess

    
   