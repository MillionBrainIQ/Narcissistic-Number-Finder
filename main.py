import math

superscripts = {
    '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴',
    '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹'
}

n = int(input("Input a positive integer: "))

def nnfinder(x):
    diglist = []
    n = x
    j = x
    digit_count = len(str(abs(j))) 
    
    if n == 0:
        diglist.append(0)
    
    while n > 0:
        diglist.append(n % 10)
        n = int(n/10)

    adding = []
    for p in diglist:
        adding.append(p ** digit_count)

    if sum(adding) == x:
        return True
    else:
        return False
        
n_num_list = []

for i in range(0, n + 1):
    if nnfinder(i):
        n_num_list.append(i)


if len(n_num_list) > 1:
    print(f"\n{len(n_num_list)} narcissistic numbers found.")
elif len(n_num_list) < 1:
    print("\n0 narcissistic numbers found")
else:
    print("\n1 narcissistic number found")

if len(n_num_list) > 0:
    print("\n\nNumber\tAddend List")     

for x in n_num_list:
    print()
    print(x, end="\t")
    
    addList = []
    
    digit_count = len(str(x)) 
    
    exp_str = ""
    for char in str(digit_count):
        exp_str += superscripts[char]

    if x == 0:
        addList.append(0)
    else:
        n = x
        while n > 0:
            addList.append(n % 10)
            n = int(n/10)
    
    output_parts = []
    for digit in addList:
        output_parts.append(f"{digit}{exp_str}")
    
    print(", ".join(output_parts))
