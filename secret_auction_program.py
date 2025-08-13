#CREATING A SECRET AUCTION PROGRAM - 
# A PROGRAM THAT ALLOWS MULTIPLE PEOPLE TO MAKE “SECRET” BIDS FOR AN ITEM. AT THE END, IT FIGURES OUT WHO MADE THE HIGHEST BID AND DECLARES THEM THE WINNER.

gavel_logo = '''
                         ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                         /_________\\
                         `'-------'`
                       .-------------.
                      /_______________\\
'''
print(gavel_logo)
print("Welcome to the secret auction program!")

# ABOVE: MULTI-LINE STRING HOLDS THE ASCII ART FOR THE GAVEL LOGO AND TWO PRINT STATEMENTS SHOW THE LOGO AND A WELCOME MESSAGE TO THE USER.


def name_and_bid():
    name=input("What is your name?\n")
    bid=int(input("How much are you bidding?\n"))

    return name,bid  #FUNCTION IS FIRST CALLED TO RECEIVE THE FIRST BIDDER'S NAME AND AMOUNT THEY ARE WILLING TO BID

# ABOVE FUNCTION: 
# - DEFINES A FUNCTION CALLED NAME_AND_BID THAT ASKS THE USER FOR THEIR NAME AND BID.
# - INPUT(...) GETS TEXT FROM THE USER; INT(...) CONVERTS THE BID TEXT INTO A WHOLE NUMBER.
# - RETURN NAME, BID SENDS THESE TWO VALUES BACK TO WHERE THE FUNCTION WAS CALLED.


name,bid = name_and_bid()

# ABOVE LINE:
# - CALLS THE FUNCTION SO THE FIRST BIDDER CAN ENTER THEIR NAME AND BID.
# - STORES THE RESULTS INTO THE VARIABLES NAME (STRING) AND BID (INTEGER).


current_bids = {}

# ABOVE LINE:
# - CREATES AN EMPTY DICTIONARY THAT WILL MAP EACH BIDDER’S NAME (KEY) TO THEIR BID AMOUNT (VALUE).


current_bids[name]=bid

# ABOVE LINE:
# - ADDS THE FIRST BIDDER’S NAME AND BID INTO THE DICTIONARY, E.G., {"ALICE": 120}.


print("\n"*300)

# ABOVE LINE:
# - PRINTS 300 NEW LINES TO “CLEAR” THE SCREEN SO THE NEXT BIDDER CAN’T SEE PREVIOUS INPUTS.


while True:
    if name and bid:
        add_bidders=input("Are they any other bidders? Yes or No\n").lower().strip()
        if add_bidders=="yes":
            name,bid = name_and_bid()
            current_bids[name]=bid
            print("\n"*300)
        else:
            break

# ABOVE BLOCK:
# - STARTS AN INFINITE LOOP TO KEEP ASKING IF THERE ARE MORE BIDDERS.
# - IF NAME AND BID ARE PRESENT (THEY ARE AFTER FIRST INPUT), IT ASKS WHETHER THERE ARE OTHER BIDDERS.
# - .LOWER().STRIP() MAKES THE ANSWER LOWERCASE AND REMOVES EXTRA SPACES.
# - IF THE USER TYPES "YES": 
#     * CALLS NAME_AND_BID() AGAIN TO GET THE NEXT PERSON’S NAME AND BID.
#     * SAVES THAT PAIR INTO THE DICTIONARY.
#     * CLEARS THE SCREEN WITH MANY NEW LINES.
# - OTHERWISE (ANYTHING NOT "YES", E.G., "NO"): BREAK EXITS THE LOOP.


highest_amount=-1
winner_name= None

# ABOVE LINES:
# - INITIALIZE VARIABLES TO TRACK THE CURRENT HIGHEST BID (START AT -1 SO ANY REAL BID WILL BE HIGHER) AND THE WINNER’S NAME (STARTS AS NONE).


for name_key,bid_amount in current_bids.items():
    if bid_amount > highest_amount:
        highest_amount=bid_amount
        winner_name=name_key

# ABOVE LOOP:
# - ITERATES THROUGH EACH KEY‑VALUE PAIR IN THE DICTIONARY: NAME_KEY IS THE BIDDER’S NAME; BID_AMOUNT IS THEIR BID.
# - IF THE CURRENT BID IS GREATER THAN THE HIGHEST SEEN SO FAR, UPDATE HIGHEST_AMOUNT AND REMEMBER THE BIDDER’S NAME AS WINNER_NAME.


print(f"The winner is {winner_name} with a bid of ${highest_amount}!")

# ABOVE LINE:
# - DISPLAYS THE FINAL RESULT, SHOWING WHO WON AND THE AMOUNT OF THE HIGHEST BID.



