import random

def bagels():
    c_ch = str(random.randint(100,999))


    l1 = ["When I say:","Pico","Fermi", "Bagels"]
    l2 = ["\tWhat I mean:", "\t\tOne digit is correct but in the wrong position","\t\tOne digit is correct and in the right position","\t\tNo digit is correct"]
    for i,j in zip(l1,l2):
        print(i,j)
        
    print("You have 10 guesses")
    g = 0
    while True:
        u_ch = input("guess the three digit number: ").strip()
        
        g +=1
        
        if len(u_ch)!=3 :
            print("Enter a three digit number only")
            g -=1
            continue
        
        else:
                
            if c_ch==u_ch:
                print(f"you won in {g} guesses")
                break
            
            elif u_ch[0]==c_ch[0] or u_ch[1]==c_ch[1] or u_ch[2]==c_ch[2]:
                print("Fermi")
                
            elif u_ch[0] in c_ch[0:3] or u_ch[1] in c_ch[0:] or u_ch[2] in c_ch[0:]:
                print("Pico")
                
            else:
                print("Bagels")
        
        if g ==10:
            print("Sorry, you're out of guess attempts\nBetter luck next time")
            break
            
        
        
def main():
    
    while True:
        bagels()
        
        k = input("Do you wan't to play again?(y/n): ").casefold().strip()
        
        if k!="y":
            print("Thanks for playing")
            break
        
main()
    


            
                
                
                
        
        
    