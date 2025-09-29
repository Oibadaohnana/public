#!/usr/bin/env python3

def user_inputs():
    bills =[]
    while True:
        name = str(input("Enter your name: ")).lower()
        if name == "q":
            print (f"{bills}  those bills are added.")
            break
        billamount= float(input("Enter the amount: "))
        comment = str(input("Enter a comment: "))
        bill = {"name": name,
                    "billamount": billamount,
                    "comment": comment
                    }
        bills.append(bill)
        
        continue


def main():
    user_inputs()

__init__ = "__main__"
if __init__ == "__main__":
    main()
