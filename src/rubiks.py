import numpy as np
import random
import time

class rubiks:
    def __init__(self):

        self.cube = np.array([np.full((3, 3), i) for i in range(6)])
        self.colors = ['W', 'R', 'Y', 'O', 'G', 'B']  # White, Red, Yellow, Orange, Green, Blue
        self.solve_cube = np.array([np.full((3, 3), i) for i in range(6)])
        self.moves = {
            'U': self.Up,
            'D': self.Down,
            'R': self.Right,
            'L': self.Left,
            'F': self.Front,
            'B': self.Back,
        }
        self.move_type = ['U','D','R','L','F','B','x','y','z']

    def __str__(self):
        faces = []
        for i, face in enumerate(self.cube):
            lignes = "\n".join(" ".join(self.colors[v] for v in ligne) for ligne in face)
            faces.append(f"Face {i}:\n{lignes}")
        return "\n\n".join(faces)

    # sens : U, D, R, L, F, B, x, y, z
    def turn(self, sens, prime=False):
        if sens in ('x', 'y', 'z'):
            self.axe(sens)
        elif sens in self.moves:
            self.moves[sens](prime)
        
    def Up(self, prime):
        n = 3 if prime else 1
        temp = [None,None,None]
        for i in range(n):
            temp[0] = self.cube[0][0][:].copy()
            temp[1] = self.cube[5][0][:].copy()
            temp[2] = self.cube[2][2][::-1].copy()

            self.cube[0][0] = self.cube[4][0]
            self.cube[5][0] = temp[0]
            self.cube[2][2] = temp[1][::-1]
            self.cube[4][0] = temp[2]

            self.rotation(1)

    def Down(self, prime): 
        n = 1 if prime else 3
        temp = [None,None,None]
        for _ in range(n):
            temp[0] = self.cube[0][2][:].copy()
            temp[1] = self.cube[5][2][:].copy()
            temp[2] = self.cube[2][0][::-1].copy()

            self.cube[0][2] = self.cube[4][2]
            self.cube[5][2] = temp[0]
            self.cube[2][0] = temp[1][::-1]
            self.cube[4][2] = temp[2]
        
        for _ in range(4 - n):
            self.rotation(3)

    def Right(self, prime): 
        n = 3 if prime else 1
        temp = [[None,None,None],[None,None,None],[None,None,None],[None,None,None]]
        for _ in range(n):
            for i in range(4):
                for j in range(3):
                    temp[i][j] = self.cube[i][j][2]

            
            for i in range(-1,3):
                for j in range(3):
                    self.cube[i+1][j][2] = temp[i][j]
            self.rotation(4)


    def Left(self, prime): 
        n = 1 if prime else 3
        temp = [[None,None,None],[None,None,None],[None,None,None],[None,None,None]]
        for _ in range(n):
            for i in range(4):
                for j in range(3):
                    temp[i][j] = self.cube[i][j][0]

            
            for i in range(-1,3):
                for j in range(3):
                    self.cube[i+1][j][0] = temp[i][j]
        for _ in range(4 - n):
            self.rotation(5)

    def Front(self, prime): 
        n = 3 if prime else 1
        temp = [[None,None,None],[None,None,None],[None,None,None],[None,None,None]]
        tab_face = [1,4,3,5]
        for _ in range(n):
            for i in range(4):
                for j in range(3):
                    if (tab_face[i] == 4): 
                        temp[i][j] = self.cube[tab_face[i]][2-j][0]
                    elif (tab_face[i] == 5):
                        temp[i][j] = self.cube[tab_face[i]][2-j][2]
                    elif (tab_face[i] == 3):
                        temp[i][j] = self.cube[tab_face[i]][0][j]
                    else:
                        temp[i][j] = self.cube[tab_face[i]][2][j]

            
            for i in range(-1,3):
                for j in range(3):
                    if (tab_face[i+1] == 4): 
                        self.cube[tab_face[i+1]][j][0] = temp[i][j]
                    elif (tab_face[i+1] == 5):
                        self.cube[tab_face[i+1]][j][2] = temp[i][j]
                    elif (tab_face[i+1] == 3):
                        self.cube[tab_face[i+1]][0][j] = temp[i][j]
                    else:
                        self.cube[tab_face[i+1]][2][j] = temp[i][j]
            self.rotation(0)

    def Back(self, prime):
        n = 1 if prime else 3
        temp = [[None,None,None],[None,None,None],[None,None,None],[None,None,None]]
        tab_face = [1,4,3,5]
        for _ in range(n):
            for i in range(4):
                for j in range(3):
                    if (tab_face[i] == 4): 
                        temp[i][j] = self.cube[tab_face[i]][2-j][2]
                    elif (tab_face[i] == 5):
                        temp[i][j] = self.cube[tab_face[i]][2-j][0]
                    elif (tab_face[i] == 3):
                        temp[i][j] = self.cube[tab_face[i]][2][j]
                    else:
                        temp[i][j] = self.cube[tab_face[i]][0][j]

            
            for i in range(-1,3):
                for j in range(3):
                    if (tab_face[i+1] == 4): 
                        self.cube[tab_face[i+1]][j][2] = temp[i][j]
                    elif (tab_face[i+1] == 5):
                        self.cube[tab_face[i+1]][j][0] = temp[i][j]
                    elif (tab_face[i+1] == 3):
                        self.cube[tab_face[i+1]][2][j] = temp[i][j]
                    else:
                        self.cube[tab_face[i+1]][0][j] = temp[i][j]
        for _ in range(4 - n):
            self.rotation(2)


    def rotation(self,face):
        temp = [None,None,None,None,None,None,None,None,None]
        coin = [None,None,None,None]
        arrete = [None,None,None,None]

        coin[0] = self.cube[face][0][0]
        coin[1] = self.cube[face][0][2]
        coin[2] = self.cube[face][2][2]
        coin[3] = self.cube[face][2][0]

        arrete[0] = self.cube[face][0][1]
        arrete[1] = self.cube[face][1][2]
        arrete[2] = self.cube[face][2][1]
        arrete[3] = self.cube[face][1][0]

        self.cube[face][0][0] = coin[3]
        self.cube[face][0][2] = coin[0]
        self.cube[face][2][2] = coin[1]
        self.cube[face][2][0] = coin[2]

        self.cube[face][0][1] = arrete[3]
        self.cube[face][1][2] = arrete[0]
        self.cube[face][2][1] = arrete[1]
        self.cube[face][1][0] = arrete[2]

    '''
    def axe(self, sens):
        if (sens == 'x'):
            temp = [None,None,None,None]
    '''

    def scramble(self):
        tab_prime = [False,True]
        list_move = []
        for i in range(10):
            r1 = random.randint(0, 5)
            r2 = random.randint(0, 1)
            self.turn(self.move_type[r1],tab_prime[r2])
            print(self)
            print("Le move fait : " + self.move_type[r1] + "Prime : " + ("oui" if tab_prime[r2] else "non") )
            #time.sleep(15)
            list_move.append(self.move_type[r1]+("'" if tab_prime[r2] else ""))
        print(list_move)


    def jouer(self,cube3d):
        self.cube3d = cube3d
        print(self)
        while (self.is_cube_solved() == False):
            m = input("Votre move : ")
            prime = False
            if (m[0] in self.move_type):
                if (len(m)==2):
                    prime = (m[1]=="'")
                self.turn(m[0],prime)
            print(self)
            self.cube3d.update()
        

    def is_face_solved(self,face):
        verif_face = True
        face_color = self.cube[face][0][0]
        i = 0
        j = 1
        while (i<3 and verif_face):
            while (j<3 and verif_face):
                verif_face = verif_face and (self.cube[face][i][j]==face_color)
                j+=1
            j=0
            i+=1
        return verif_face


    def is_cube_solved(self):
        verif_cube = True
        i = 0
        while (i<6 and verif_cube):
            verif_cube = verif_cube and self.is_face_solved(i)
            i+=1
        return verif_cube

