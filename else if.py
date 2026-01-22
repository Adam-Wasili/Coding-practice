
largest = None
smallest = None
while True:
    num =input(" Enter a number: ")
    if num == "done":
        break
    try:
        num = float(num)
    except:
        print(" Invalid input!")
        continue
    if largest == None:
        largest = num
    elif smallest == None:
        smallest = num
    elif num > largest :
        largest = num
    elif num < smallest:
        smallest = num

print("maximum is :", int(largest))
print("minimum is :", int(smallest))