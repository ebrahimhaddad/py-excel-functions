import math
def eh(inp, excelcommand):
    
    # Returns the absolute value of a number.
    def abs_(inn):
        try:
            return abs(float(inn))
        except (ValueError, TypeError):
            return "#VALUE!"
     
    # Returns the average (arithmetic mean) of the arguments.
    def average(inn):
        try:
            if hasattr(inn, '__iter__') and not isinstance(inn, (str)):
                final_sum = sum_(inn)
                if inlist(inn) == 0:
                    return "#DIV/0!"
                return final_sum/inlist(inn)
            elif isinstance(inn, (int, float)):
                return inn
        except:
            return "#VALUE!" 
    
    # Converts a binary number to decimal.
    def bin_to_dec(inn):
        try:
            inn = str(inn)
            power = len(inn)
            ret = 0
            for i in inn :
                if i == '0' or i == '1':
                    power -= 1
                    ret += int(i) * 2 ** power
                else:
                    return "#NUM!" 
            return ret
        except (ValueError, TypeError):
            return -1
    
    # Converts a binary number to hexadecimal.
    def bin_to_hex(inn):
        try:
            inn = str(inn)
            biggest_part_len = len(inn) % 4 if len(inn) % 4 != 0 else 4
            count_parts = int((len(inn) - 1) / 4) + 1
            first_loop = True
            ind = 0
            hexa = ''
            for i in range(count_parts):
                m = biggest_part_len if first_loop else 4
                first_loop = False
                this_loop_value = ''
                for j in range(m):
                    this_loop_value += inn[ind]  
                    ind += 1
                val = bin_to_dec(this_loop_value)
                if isinstance(val, int):
                    if val < 10:
                        hexa += str(val)
                    else:
                        hexa += chr(val + 55)
                else:
                    return "#NUM!" 
            return hexa
        except (ValueError, TypeError):
            return -1

    # Converts a binary number to octal.
    def bin_to_oct(inn):
        try:
            inn = str(inn)
            biggest_part_len = len(inn) % 3 if len(inn) % 3 != 0 else 3
            count_parts = int((len(inn) - 1) / 3) + 1
            first_loop = True
            ind = 0
            octa = ''
            for i in range(count_parts):
                m = biggest_part_len if first_loop else 3
                first_loop = False
                this_loop_value = ''
                for j in range(m):
                    this_loop_value += inn[ind]  
                    ind += 1
                val = bin_to_dec(this_loop_value)
                if isinstance(val, int):
                    octa += str(val)
                else:
                    return "#NUM!" 
            return octa
        except (ValueError, TypeError):
            return -1

    # Rounds a number down to the nearest integer.
    def int_(inn):
        try:
            return math.floor(float(inn))
        except (ValueError, TypeError):
            return "#VALUE!"
    
    # The SUM function adds values.
    def sum_(inn):
        try:
            final_sum = 0
            if hasattr(inn, '__iter__') and not isinstance(inn, (str)):
                for i in inn:
                    if isinstance(i, (int, float)):
                        final_sum += i
                return final_sum
            elif isinstance(inn, (int, float)):
                return inn
        except (ValueError, TypeError):
            return "#VALUE!"
    
    # Non-Excel function that counts differnt types in a list
    def inlist(inn, what = 'number'):
        try:
            if hasattr(inn, '__iter__') and not isinstance(inn, str):
                if what == 'number':
                    coun = 0
                    for item in inn:
                        if isinstance(item, (int, float)):
                            coun += 1
                    return coun
                elif what == 'string':
                    coun = 0
                    for item in inn:
                        if isinstance(item, str):
                            coun += 1
                    return coun
            else:
                return 0
        except (ValueError, TypeError):
            return -1
    # ********************************* End of functions
    
    # Returns the absolute value of a number.
    if excelcommand.lower() == "abs":
        return abs_(inp)
    
    # Returns the average (arithmetic mean) of the arguments. 
    elif excelcommand.lower() == "average":
        return average(inp)
       
    # Converts a binary number to decimal.
    elif excelcommand.lower() == "bin2dec":
        return bin_to_dec(inp)
    
    # Converts a binary number to hexadecimal.
    elif excelcommand.lower() == "bin2hex":
        return bin_to_hex(inp)
    
    # Converts a binary number to octal.
    elif excelcommand.lower() == "bin2oct":
        return bin_to_oct(inp)
        
    
    # Rounds a number down to the nearest integer.
    elif excelcommand.lower() == "int":
        return int_(inp)
    
    # The SUM function adds values.
    elif excelcommand.lower() == "sum":
        return sum_(inp)

    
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

    
exl = [1,23]
exn = 111106
prn = eh(exn,"bin2oct")
print("Returned: ", prn)
