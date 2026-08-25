reponses_positives = [ "oui", "ouais", "d'accord", "absolument", "bien sûr", "ok", "parfait", "exactement", "certainement", "entendu" ]
reponses_negatives = [ "non", "jamais", "pas du tout", "aucunement", "impossible", "négatif", "sûrement pas", "absolument pas", "hors de question", "refus" ]
def analyse(dépenses,budget):
    reste=0
    total=0
    dépen_max=0
    element_max=""
    for element in dépenses.keys():
        if dépen_max<dépenses[element][0]*dépenses[element][1]:
            dépen_max=dépenses[element][0]*dépenses[element][1]
            element_max=element
        total+=dépenses[element][0]*dépenses[element][1]
    reste=budget-total
    if reste<0:
        print(f"Tu es endetté bro... 😅 Tu dois {-reste}$ ! Cette semaine ton budget était de {budget}$, il ne te reste plus rien. Ta dépense la plus élevée avait le nom de {element_max} avec un prix total de {dépen_max}$ ! 😯")
    elif reste<5:
        print(f"Tu aurais pu faire plus d'économie mais bon... ça va ☺️. Cette semaine ton budget était de {budget}$, il te reste désormais {reste}$. Ta dépense la plus élevée était {element_max} avec un prix total de {dépen_max}$ ! 😯")
    else:
        print(f"Cette semaine ton budget était de {budget}$, il te reste désormais {reste}$. Ta dépense la plus élevée était {element_max} avec un prix total de {dépen_max}$ ! 😯")
    return reste,total,dépen_max,element_max

def entrées(réponses_positives, réponses_négatives, budget):
    print("Je suis là pour gérer tes dépenses de supermarché, appelle moi Tchaley ! Je connais déjà ton budget donc ne t'inquiète pas 😁")
    dico_dépen={}
    objet=""
    quantité=""
    prix=""
    com=input("Pouvons nous commencer ? : ")
    ONI=True
    if com.lower() in réponses_positives:
        while ONI==True:
            objet=input("Qu'as tu acheté ? : ")
            if objet.isdigit():
                print("Que des chiffres ? okay...")
                com=input("Tu es sûr ? : ")
                if com.lower() in réponses_positives:
                    objet=input("Donne moi le nom de l'objet : ")
                elif com.lower() in réponses_négatives:
                    print("Okay, c'est toi qui voit...")
                else:
                    print("Bon... Okay on va dire que c'est une faute de frappe...")
                    objet=input("Donne moi le VRAI nom de l'objet : ")
                    if not objet.isalpha():
                        return "Soyons sérieux..."
            quantité=input("Très bien. Tu en as pris combien ? : ")
            assert quantité.isdigit(), "Un vrai nombre là..."
            quantité=int(quantité)
            prix=input("Et finalement le truc là t'as couté combien ? : ")
            assert prix.isdecimal(), "Un vrai prix là..."
            prix=float(prix)
            dico_dépen[objet]=[prix,quantité]
            Question=input("Il y en a encore ? : ")
            if Question.lower() in réponses_positives:
                ONI=True
            elif Question.lower() in réponses_négatives:
                ONI=False
            else:
                Question=input("C'est une faute de frapppe je suppose. Y en a t il en supplément ? : ")
                if Question.lower() in réponses_positives:
                    ONI=True
                elif Question.lower() in réponses_négatives:
                    ONI=False
                else:
                    return "Hmm..."
    analyse(dico_dépen, budget)         

entrées(reponses_positives,reponses_negatives,3)
