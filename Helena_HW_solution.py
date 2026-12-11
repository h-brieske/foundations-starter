def get_shopping_info():
    ' ' ' This function gets input from the user for a shopping trip. The user should provide their overall budget and different prices of items beyond neessities that they want to buy. This function returns the inputs that have been stored as a list ' ' '
    info = {}
    objects = (input("Please type the items you want, seperated by commas: "))
    seperate_items = objects.split(",")

    shopping_info = (input("Please type the prices of the items you want, seperated by commas: "))
    seperate = shopping_info.split(",")
    prices = [float(i) for i in seperate]
    
    for i in range(len(seperate_items)):
        info[seperate_items[i].strip()] = [prices[i]]
    
    budget = float(input("Please type your total budget for shopping, in numbers only: "))
    
    return budget,info

def sum_expenditure(prices):
    ' ' 'This function determines the sum, meaning the overall amount of money that was spent' ' '
    #This subfunction will help students practice nested loops
    total= 0
    for index in range(len(prices)):
        for j in range(len(prices[index])):
            total = total + prices[index][j]
    print(f"Total: {total:.2f}")
    return total

def budget_check(total, budget):
    ' ' ' This function checks whether the trip is within the users budget. ' ' '
    if total == budget or total<budget:
        print("Your trip is within your budget")
    else:
        print("Your trip is not within your budget")
        
def main():
    #calls get_shopping_info
    budget, info = get_shopping_info()
    #calles sum_expenditure
    total = sum_expenditure(list(info.values()))
    #calls budget_check
    budget_check(total, budget)
    

if __name__ == "__main__":
    main()
    print("The End")
