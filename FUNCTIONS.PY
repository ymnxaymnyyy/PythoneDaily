pos=[]
neg=[]

while(True):
    num = int(input('ra9m : '))
    if num > 0:
        pos.append(num)
    elif num < 0:
        neg.append(num)
    else:
        somme_pos=0
        for n in pos:
            somme_pos+=n
        moy_pos=somme_pos/len(pos)
        print(f"Positive : {pos} , taille = {len(pos)},somme ={somme_pos}, moyenne = {moy_pos}")
        somme_neg=0
        for n in neg:
            somme_neg+=n
        moy_neg=somme_neg/len(neg)
        print(f"Negative : {neg} , taille = {len(neg)},somme ={somme_neg}, moyenne = {moy_neg}")
        break