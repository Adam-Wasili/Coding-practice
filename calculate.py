#Decorators in python are used to modify the behavior of functions or
#methods without changing their code

def decor_result(result_function):
    def distinction(marks):
        results  = []
        for m in marks:
            if m >= 80:
                print("DISTINCTION")
            result.append(result_function([m]))
        return distinction
@decor_result
def result(marks):
    for m in marks:
        if m >= 33:
            pass
        else:
            print("FAIL")
            return "fail"
    else:
        print("PASS")
        return "pass"
results = result([33, 79,90, 28,46, 42, 80])

print("result", result)


