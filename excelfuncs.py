import math
def eh(inp, excelcommand = "int"):
    # Rounds a number down to the nearest integer.
    def int_(inn):
        try:
            return math.floor(float(inp))
        except (ValueError, TypeError):
            return "#VALUE!"
        
    def bin_to_dec(inn):
        inn = str(inn)
        cou = 0
        ret = 0
        for i in inn :
            cou += 1
            if i.isnumeric() and (i == '0' or i == '1'):
                powe = len(inn) - cou
                ret += int(i) * 2 ** powe
            else:
                return "#VALUE!" 
        return ret
    # End of functions
    
    # Rounds a number down to the nearest integer.
    if excelcommand.lower() == "int":
        return int_(inp)
    
    elif excelcommand.lower() == "sum":
        sum = 0
        for i in inp:
            if str(type(i))=='<class \'float\'>' or str(type(i))=='<class \'int\'>':
                sum = sum + i
        return sum
    
    elif excelcommand.lower() == "average":
        sum = 0
        cou = 0
        for i in inp:
            cou += 1
            if str(type(i))=='<class \'float\'>' or str(type(i))=='<class \'int\'>':
                sum = sum + i
        return sum/cou
    
    elif excelcommand.lower() == "count":
        cou = 0
        for i in inp:
            if str(type(i))=='<class \'float\'>' or str(type(i))=='<class \'int\'>':
                cou += 1    
        return cou
    
    elif excelcommand.lower() == "counta":
        cou = 0
        for i in inp:
            cou += 1
        return cou
    
    elif excelcommand.lower() == "unique":
        mySet = set()
        out = []
        for i in inp:
            mySet.add(i)
        for i in mySet:
            out.append(i)
        return out
    
    elif excelcommand.lower() == "abs":
        if inp < 0: inp = inp * -1
        return inp
    
    elif excelcommand.lower() == "bin2dec":
        return bin_to_dec(inp)
    
    # Converts a binary number to hexadecimal.
    elif excelcommand.lower() == "bin2hex":
        biggest_part_len = len(inp) % 4 if len(inp) % 4 != 0 else 4
        count_parts = int((len(inp) - 1) / 4) + 1
        first_loop = True
        ind = 0
        hexa = ''
        for i in range(count_parts):
            m = biggest_part_len if first_loop else 4
            first_loop = False
            this_loop_value = ''
            for j in range(m):
                this_loop_value += inp[ind]  
                ind += 1
            if this_loop_value == '1010':
                this_loop_value = 'A'
            elif this_loop_value == '1011':
                this_loop_value = 'B'
            elif this_loop_value == '1100':
                this_loop_value = 'C'
            elif this_loop_value == '1101':
                this_loop_value = 'D'
            elif this_loop_value == '1110':
                this_loop_value = 'E'
            elif this_loop_value == '1111':
                this_loop_value = 'F'
            else:
                this_loop_value = str(bin_to_dec(this_loop_value))
            hexa += this_loop_value
        return hexa
    
    # Converts a binary number to octal.
    elif excelcommand.lower() == "bin2oct":
        biggest_part_len = len(inp) % 3 if len(inp) % 3 != 0 else 3
        count_parts = int((len(inp) - 1) / 3) + 1
        first_loop = True
        ind = 0
        octa = ''
        for i in range(count_parts):
            m = biggest_part_len if first_loop else 3
            first_loop = False
            this_loop_value = ''
            for j in range(m):
                this_loop_value += inp[ind]  
                ind += 1
            octa += str(bin_to_dec(this_loop_value))
        return octa
    else:
        return "#NAME?"
    
exl = [12, 9, 6, 9]
exn = '-25.25'
prn = eh(exn,"int")
print("Returned: ", prn)
