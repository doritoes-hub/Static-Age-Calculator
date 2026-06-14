import sys

("Welcome to Age Calculator")
CURRENT_YEAR = 2026
CURRENT_MONTH = 6
CURRENT_DATE = 14

while True:
    
    while True:
        user_1 = input("\nEnter your birth year: ")
        if user_1 != "" and user_1.isdigit():
            birth_year = int(user_1)
            if 1915 <= birth_year < CURRENT_YEAR:                  
        
                    is_leap = birth_year in {1916, 1920, 1924, 1928, 1932, 1936, 1940, 1944,
                                         1948, 1952, 1956, 1960, 1964, 1968, 1972, 1976,
                                         1980, 1984, 1988, 1992, 1996, 2000, 2004, 2008,
                                         2012, 2016, 2020, 2024}
                    break
            print("Invalid year. Please try again.")

    
    while True:
        user_2 = input("Enter your birth month (1-12): ")
        if user_2 != "" and user_2.isdigit():
            birth_month = int(user_2)
            if 1 <= birth_month <= 12:
                break 
        print("Invalid month. Please try again.")

    
    while True:
        user_3 = input("Enter your birth date: ")
        if user_3 != "" and user_3.isdigit():
            birth_date = int(user_3)
            
            
            is_valid_date = False
            if birth_month in {4, 6, 9, 11} and 1 <= birth_date <= 30:
                is_valid_date = True
            elif birth_month in {1, 3, 5, 7, 8, 10, 12} and 1 <= birth_date <= 31:
                is_valid_date = True
            elif birth_month == 2 and 1 <= birth_date <= 28:
                is_valid_date = True
            elif birth_month == 2 and is_leap and birth_date == 29: 
                is_valid_date = True
                
            if is_valid_date:
                break
        print("Invalid date for the selected month/year. Try again.")

    
    input("\nPress Enter to calculate age...")
    print("Calculating your age...")
    
    age = CURRENT_YEAR - birth_year
    if birth_month >= CURRENT_MONTH:
        month = 12 - birth_month + CURRENT_MONTH
    else:
        month = CURRENT_MONTH - birth_month
        
    
    
    if (CURRENT_MONTH, CURRENT_DATE) < (birth_month, birth_date):
        age -= 1
        
        
         
    print("You are " + str(age) + " years " + str(month) + " months " + "old!")
    
    
    choice = input("\nDo you want to calculate another age? (yes/no): ").lower()
    if choice != 'yes':
        print("Thank you for using Age Calculator!")
        sys.exit()
