try:
    num1, num2 = eval(input("enter two number separated by, comma"))
    ans = num1/num2
    print('the result is', ans)
except ZeroDivisionError:
    print("division by zero is an error")
except SyntaxError:
    print("You did not add a comma")
except:
    print("wrong input")
else:
    print("code is excecuted")
finally:
    print("this will excecute no matter what")
