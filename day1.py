import math


with open('input_day1.txt', 'r') as file:
    code = 50
    pointerlist = []
    for i, line in enumerate(file) :
        if not line:
            continue

        # if i>100:
        #     break

        parts = line.strip()
        first_char = parts[0]
        number = int(parts[1:])

        if first_char == "L":
          code = code - number
        else :
            code = code + number
        
        # if code == 0:
        #   pointerlist.append(code)
        #   print(code)
        #   print(pointerlist.count(0))
        # else:
        key_check = code / 100

        if key_check >= 1 :
            code = code - 100*math.floor(key_check)
        elif key_check <= -1 :
            code = code - 100*math.ceil(key_check)
        elif key_check < 0 :
            code = code + 100
        else :
            code
        pointerlist.append(code)
        print(code)
        print(pointerlist.count(0))

print(pointerlist.count(0))   