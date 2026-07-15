print('---------------------------------------------------------------------')
print("----------- Welcome  to Pattern Generate  And Number Anlyzer ( jaydeep . Pr ---------")
print('---------------------------------------------------------------------')
print()
print('            ***                     ')
print('_____________________________________')
print()
print(" Select Any Option in this list :                  |")
print()
print('_____________________________________')
print()
print(" 1 . Pyramid       |")      
print(" 2 . Left - Angled Traingle         |")
print(" 3 . Right - Angled Traingle                       |")
print(" 4 . Anlyze a Range of Number       |")
print("                                    |")
print('_____________________________________')
print()
print("              ***                   ")
print()
choies = int(input(' >  Enter choies : ' ))
print("________")
match choies :
    case 1:
        print('')
        print("Your choies is : Pyramid ")
       
        print('---------------------------------------')
        print()
        print()
        a = int(input('Enter Raw Number for Pattern :'))
       
        print('---------------------------------------')
        print()
        print('--------- Pattern ------------')
        print()
        for i in range(1,a+1):
            for _ in range(a,i,-1):
                print("",end = " ")
            for j in range(1,i+1):
                print(j,end = " ")
            print()
        print('             ***              ')
        print('  Thank you for give a Task   ')
        print('             ***              ')
    case 2 :
        print('')
        print("Your choies is : Left - Angled Traingle ")
       
        print('---------------------------------------')
        print()
        print()
        a = int(input('Enter Raw Number for Pattern :'))
       
        print('---------------------------------------')
        print()
        print('--------- Pattern -------')
        print()
        for i in range(1,a+1):
            for _ in range(a,i,-1):
                print(" ",end = " ")
            for j in range(1,i+1):
                print(j,end = " ")
            print()
        print()
        print('             ***              ')
        print('  Thank you for give a Task   ')
        print('             ***              ')

    case 3 :
        print('')
        print("Your choies is : Right - Angled Traingle ")
       
        print('---------------------------------------')
        print()
        print()
        a = int(input('Enter Raw Number for Pattern :'))
       
        print('---------------------------------------')
        print()
        print('--------- Pattern -------')
        print()
        for i in range(1,a+1):
            for _ in range(a,i,-1):
                print(" ",end = " ")
            for j in range(1,i+1):
                print(j,end = " ")
            print()
        print()
        print('             ***              ')
        print('  Thank you for give a Task   ')
        print('             ***              ')

    case 4:
        print()
        print("  >> Your choies is : Anlyze a Range of Number  << ")
        print()
        print('** Anlyze a Range of Number ****')
        print()
        print('______________')
        print()
        a = int(input('> Enter the start of the range number :'))
        b   = int(input('> Enter the end of the range number :'))
        total_sum = ( a + b )
        print()
        print('______________')
        print()
        for i in range(a, b+1):
            if i % 2 == 0:
                print(f"Number  {i} is  :   Even ")
            else:
                print(f"Number  {i} is  :   Odd")
        print()
        print('------------------------------------------------------')
        print()
        print(f"Sum of all Number from {a} to {b} is : {total_sum}")
        print()
        print('------------------------------------------------------')
        print()
        print('             ***              ')
        print('  Thank you for give a Task   ')
        print('             ***              ')


    case _:
        print()
        print("~~~ Your choies is : Not Valid..... ~~~~   ")
        print()


print('             ***              ')
print('  Thank you for Vist My project    ')
print('             ***              ')
