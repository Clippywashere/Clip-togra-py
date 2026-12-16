from random import randint,choices

def pseudomorse_encrypt(chaining,ptext,keys):
    four_lettered_morse = ["-...","-.-.","..-.","....",".---",".-..",".--.","--.-","...-","-..-","-.--","--.."]
    c1text = str()
    cftext = str()

    for i in ptext:
        if i != " ":
            j = "0" + bin(ord(i))[2:]
            for k in j:
                c1text += {"1":"-","0":"."}[k]
    for i in choices(["-","."],k= randint(1,7)):
        c1text += i

    while len(c1text) > 0:
        morse_length = choices([1,2,3,4],weights= (0.2177,0.2535,0.3107,0.2181))[0]
        if morse_length != 4 or c1text[0:morse_length] in four_lettered_morse:
            cftext += c1text[0:morse_length] 
            cftext += " "
            c1text = c1text[morse_length:]

    return cftext

def pseudomorse_decrypt(chaining,ctext,keys):
    p1text = str()
    pftext = str()

    for i in ctext:
        if i != " ":
            p1text += {"-":"1",".":"0"}[i]
    
    for j in range(0,int(len(p1text)/8)):
        pftext += chr(int(p1text[8*j:8*(j +1)],2))
    
    return pftext

def pseudomorse_driver(mode,chaining,itext,keys):
    if mode == 1:
        return pseudomorse_encrypt(chaining,itext,keys)
    else:
        return pseudomorse_decrypt(chaining,itext,keys)