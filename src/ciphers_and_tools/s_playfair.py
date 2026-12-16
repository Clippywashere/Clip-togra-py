from constructors_and_validators import polybiussquare_constructor, polybius_input_validator

def playfair_encrypt(chaining,ptext,keys):
    polybiussquare, excluded_letter, replacement_letter = polybiussquare_constructor(chaining,keys)
    ptext_25 = str()
    c1text = str()
    c1text_list = list()
    cftext = str()

    ptext_25 = polybius_input_validator(ptext,excluded_letter,replacement_letter)

    for i in range(len(ptext_25) -1):
        if ptext_25[i] == ptext_25[i +1]:
            c1text += ptext_25[i] + "X"
        else: c1text += ptext_25[i]
    c1text += ptext_25[len(ptext_25) -1]

    if len(c1text) %2 == 1:
        c1text += "X"

    for i in range(0,len(c1text),2):
        c1text_list.append(c1text[i] + c1text[i +1])

    for i in c1text_list:
        l1_row_index = int(5)
        l1_col_index = int(5)
        l2_row_index = int(5)
        l2_col_index = int(5)
        for j in polybiussquare:
            if i[0] in j:
                l1_row_index = polybiussquare.index(j)
                l1_col_index = j.index(i[0])
            if i[1] in j:
                l2_row_index = polybiussquare.index(j)
                l2_col_index = j.index(i[1])
            if l1_row_index != 5 and l2_row_index != 5:
                if l1_row_index == l2_row_index:
                    cftext += polybiussquare[l1_row_index][(l1_col_index +1) %5] +polybiussquare[l2_row_index][(l2_col_index +1) %5]
                    l1_row_index = int(5)
                elif l1_col_index == l2_col_index:
                    cftext += polybiussquare[(l1_row_index +1) %5][l1_col_index] +polybiussquare[(l2_row_index +1) %5][l2_col_index]
                    l1_row_index = int(5)
                else:
                    cftext += polybiussquare[l1_row_index][l2_col_index] +polybiussquare[l2_row_index][l1_col_index]
                    l1_row_index = int(5)

    return cftext

def playfair_decrypt(chaining,ctext ,keys):
    polybiussquare, excluded_letter, replacement_letter = polybiussquare_constructor(chaining,keys)
    p1text_list = list()
    pftext = str()

    ctext = ctext.upper()

    for i in range(0,len(ctext),2):
        p1text_list.append(ctext[i] + ctext[i +1])

    for i in p1text_list:
        l1_row_index = int(5)
        l1_col_index = int(5)
        l2_row_index = int(5)
        l2_col_index = int(5)
        for j in polybiussquare:
            if i[0] in j:
                l1_row_index = polybiussquare.index(j)
                l1_col_index = j.index(i[0])
            if i[1] in j:
                l2_row_index = polybiussquare.index(j)
                l2_col_index = j.index(i[1])
            if l1_row_index != 5 and l2_row_index != 5:
                if l1_row_index == l2_row_index:
                    pftext += polybiussquare[l1_row_index][(l1_col_index -1) %5] +polybiussquare[l2_row_index][(l2_col_index -1) %5]
                    l1_row_index = int(5)
                elif l1_col_index == l2_col_index:
                    pftext += polybiussquare[(l1_row_index -1) %5][l1_col_index] +polybiussquare[(l2_row_index -1) %5][l2_col_index]
                    l1_row_index = int(5)
                else:
                    pftext += polybiussquare[l1_row_index][l2_col_index] +polybiussquare[l2_row_index][l1_col_index]
                    l1_row_index = int(5)
        
    return pftext

def playfair_driver(mode,chaining,itext,keys):
    if mode == 1:
        return playfair_encrypt(chaining,itext,keys)
    else:
        return playfair_decrypt(chaining,itext,keys)