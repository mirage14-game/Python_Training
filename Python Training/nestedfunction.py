def disp():
    def show():
        return "Pehle Hum !!"
    result = show() + " Ab Hum !!"
    return result
print(disp())

def disp(a):
    def show():
        return "Pehle Hum !!"
    result = show() + a + " Ab Hum !!"
    return result
print(disp(" Mai Bhi Hun...."))