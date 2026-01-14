#labyrinthe
 naviguer  dans un labyrinthe generer aléatoirement pour atteindre une sortie.
votre personnage est répreésenté par la lettre P
La sortie par le lettre S QUI DOIT etre en bordure
les chemins par un point 
les murs par#
organiser correctement le code:
main.py=>point d' entrée
labyrinthe.py=>générer la gestion du labyrinthe
joueur.py=>logique du joueur
affivhage.py=>



        


def joueur():
            joueur = (0,0)
            labyrinthe = generer_labyrinthe()
            while not est_arrivé(joueur,TAILLE):
                  afficher_labyrinthe(labyrinthe,joueur)
                  direction = input("déplacement(z/q/s/d) : ")
                  joueur = deplacer__joueur(labyrinthe,joueur,direction)



             afficher_labyrinthe(labyrinthe,joueur,direction)
           print("vous avez trouvé la sortie !"" )
                 

        #uncondition __main__
        if __name__ == "__main__"
           jouer()


TAILLE = 10
def generer_labyrinthe(taille=TAILLE):
    labyrinthe = [[0 for _ in range(taille)]]for _ in range(taille)]
    #deux dimensions donc deux boucles for
    #le _ est une convention pour indiquer qu' on utilise pas la variable de boucle
    for i in range(taille):
    for j in range(taille):
        if random.random() < 0.3:#on va avoir 30% de chance d'avoir un mur
             labyrinthe[1][j] = 1 #1 = 