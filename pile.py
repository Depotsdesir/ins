import random
import time
def gae():
    nombre = input("jai ")
    numbre =int(nombre)
    print ("jai {} ans, \nnous somme tous tres fier de vous, \nlannee prochain tauras {} ans" .format(numbre))

def pilage_papier():
    while True:
        temps_de_fois= input("si tas une papier tres fin, seulement 1mm en minceur, mais avez vous jamais imagine quelle serais son hauteru si on le plie de plus en plus \nQuedeviandra t il.\npour ca, nous voous invitons de simplement typer les nombres de fois que tu veux le plier ").strip()
        try:
            val=int(temps_de_fois)
            break

        except  ValueError: 
            temps_de_fois= input("tu sais quil doit etre un nombre entier ")
    hauteur= (0.001*2**temps_de_fois)
    if  hauteur>= 1000:
            print("le papier a devenu tres grand, measurant autour de {} km.".format(hauteur%1000))
    elif hauteur<1000 and hauteur>1:
            print ("le paper a bien grandi, measurant autout de {}m.".format(hauteur))
    else:
         print("le change nest pas beaucoup, cependent, si tu continu va voir comment sa hauteur va augmenter plus vite. Maintenant ca measure autour de {}m".format(hauteur))
    time.sleep(3)
    print("nous vous remercie beuaocup davoir chosir de partciper a ce jeu.")
    
    time.sleep(5)
def anniversaire():
         x=random.randint(2004, 2007)
         temps=("jan", "fev", "mar", "avr", "mai", "jun", "jul", "aug", "sep", "oct", "nov", "dec")
         y=random.choice(temps)
         zpos={"jan":31, "fev":28, "mar":31, "avr":30, "mai":31, "jun":30, "jul":31, "aug":31, "sep":30, "oct":31, "nov":30, "dec":31}
        if y =="fev" (x%4 ==0 and x%100==0) or x%400==0:
                o= 29
            else:
                o= zpos
        z= random.randint(1,o)
        return [x, y, z]
print ("tes encore la, que tes persistant comme une personne totalement amourouse. \nlaisse moi devinier ton anniversair est a {}, ".format(anniversaire))

print("si cest pas le cas, jespere jaurai une meillure chance la prochaine fois")

    
    

    
    
    
