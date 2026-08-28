try:
    a=[1,2,3,4 ]
    print(a[6])
except IndexError:
    print("eroor csnt find thid index")
except ValueError:
    print("error:invalid input")
except ZeroDivisionError:
    print("error: cant divisible by zero")
else:
    print("no error",a)
finally:
    print("exception compleated")