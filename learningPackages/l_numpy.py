import numpy as np

a = np.array([[3,2,1,5],[4,6,8,7]])

print("Start")

print("a.ndim : ", a.ndim)      #Nombre de dimension de l'array
print("a.shape : ", a.shape)    #Tuple de la taille de chaque dimension avec a c'est donc (2,4)
print("a.size : ", a.size)      #Juste le nombre d'élement de l'array
print("a.dtype : ", a.dtype)    #Type de variable stocker dans l'array

b = np.zeros((5,3)) #Crée un array remplie de 0
# Meme choses pour np.ones(n), np.empty(n) crée un array vide pour optimiser le stockage 
# utilisable et utile que si on veut modifier les valeur juste apres
# np.arange() un peu comme la fonction range()
print("Array b : ", b)

c = np.linspace(0, 10, num=5)   #Crée un array avec des nombre espacé d'une certaine façon
print("Array(np.linspace(0, 10, num=5)) : ", c)

x = np.ones(2, dtype=np.int64)  #Lors de la création d'une array, le mot dtype permet de choisir quelle
# type de variable ets utilisé dans l'array : par défaut virgule flotante : np.float64

print("Array de deux int64 de 1 : ", x)

"""Méthode sur array : """

np.sort(a)  #Renvoie l'array trier par ordre croissant
print("array a de trier : ", np.sort(a))

test = np.array([1,2,3,4,5,6,7,8,9])

print(test[::-1])
