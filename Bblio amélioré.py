
print('=====Un Mini Bibliothèque=====')
Listes=[]
Auteur=[]
Dispo =[]
class Livre():
    def __init__(self):
      
        pass
    def infos(self):
         try:
         
             if  not Listes:
                 print("La liste est vide !" )
             else :
                  choix=input('Saisissez le numero du livre :')
                  b= int(choix) 
                  if b >len(Listes ):
                      print("Ce livre n' existe pas dans la bibliothèque !")
                  else :
                      print("")
                  
                      print("Le livre est :",Listes[b-1])
                      print('Son Auteur est :',Auteur[b-1])
                      print("Disponible :",Dispo[b-1])
                      print("")
         except Exception as u:
              print("Entrée Invalide !")  
              
class Bibliotheque(Livre):
    def  __init__(self):
                super().__init__()
                self.livre=Livre
                self.auteur=Auteur
                self.situation='situation'
    def ajouter(self):
             
             try :
                  while True:
                         livre=input("Le nom du titre ici ou 'q'  pour quitter :").capitalize()
                         if livre == 'Q':
                             
                             print("Ajout terminé !")
                             print("")
                             break
                         
                         else:
                             auteur=str(input("Le nom d'auteur ici :")).capitalize()
                             if len(livre)<3 or len(auteur)<3:
                                   print("Nom du livre ou de l'Auteur incorrect")
                             else :     
                                  print('Vous avez ajouté le livre:',livre,'et son auteur :',auteur)
                                  Listes.append(livre)
                                  Auteur.append(auteur)
                                  Dispo.append('Oui')
                  
           
             except Exception as e :
                 print('Enregistement invalide:',{e},)             
    def afficher(self) :
              if not Listes or not Auteur :
                  print("")
                  print("La liste des livres est vide !")    
                  print("")
              else :
                  print('')
                  print("===La liste des livres est :")
                  for i, (livre, auteur) in enumerate(zip(Listes,Auteur ),start=1):
                      
                      print(f"{i}.{livre} de {auteur}") 
                      print('')
      
    def emprunter(self):
         
         if not Listes :
             print("Il n' y a aucun livre à emprunter")
         else :
             emp = int(input('Saisissez le numero du livre que tu veux : '))
             if emp > len(Listes) :
                 print("Ce livre n'existe pas !")
             else :
               Dispo[emp-1] = 'Non'
               
               
               print('Vous avez emprunté le livre :', Listes[emp-1])
       
    def retourner(self):
         try:
                        
                      if not Listes:
                          print("La bibliothèque n' a aucun livre pour le moment !")
                      else :
                           ret =input("Ecrire le numero du livre retourné :")
                           re= int(ret) 
                           
                           if Dispo[re-1] =="Oui":
                                  print("Le livré n'est pas prêté !")
                           else :
                                   
                                   Dispo[re-1]='Oui'
                                   print('')
                                   print("Merci d' avoir retourner le livre :",Listes[re-1])
                            
         except Exception as u:
              print("Entrée Invalide !")          
li=Bibliotheque()      
li.infos()   
          
while True :
    print("====Menu===")
    print("1. Ajouter")
    print("2. Afficher la liste")
    print("3. Informations du livre")
    print("4. Emprunter")
    print("5. Retourner le livre ")
    print("6. Quitter")
    choice = input("Saisissez le numero de choix :")
    if choice == '1':
        li.ajouter()
    elif choice =='2':
         li.afficher()
    elif choice == '3':
         li.infos()
    elif choice == '4' :
         li.emprunter()
    elif choice == '5':
         li.retourner()
    elif choice == '6':
          print("Vous avez quitté, Au revoir !")
          break
          
    else :
         print('Une bonne valeur svp !')
         print('')
         continue
         
