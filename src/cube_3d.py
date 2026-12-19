import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

class cube_3d:
    def __init__(self,rubiks):

        self.rubiks = rubiks
        self.color = ['white', 'red', 'yellow', 'orange', 'green', 'blue']


        self.frame = plt.figure().add_subplot(projection='3d')
        self.frame.set_axis_off()
        self.frame.set_xlim(0, 4)
        self.frame.set_ylim(0, 4)
        self.frame.set_zlim(0, 4)
        self.frame.set_box_aspect((1, 1, 1))
        
        self.creer_polygone()
        self.update_color()

        self.collection_polygone = Poly3DCollection(self.sticker,facecolors=self.sticker_color,edgecolors='black')

        self.frame.add_collection3d(self.collection_polygone)



        
        plt.ion()
        plt.show(block=False)

    def show_final(self):
        plt.ioff()
        plt.show()

    def creer_polygone(self):
        self.sticker = []
        # Face 0 
        for y in range(3):
            for x in range(3):
                temp = []
                temp.append((x,3-y,0))
                temp.append((x+1,3-y,0))
                temp.append((x+1,2-y,0))
                temp.append((x,2-y,0))
                self.sticker.append(temp)
        
        # Face 1
        for y in range(3):
            for x in range(3):
                temp = []
                temp.append((x,3,3-y))
                temp.append((x+1,3,3-y))
                temp.append((x+1,3,2-y))
                temp.append((x,3,2-y))
                self.sticker.append(temp)
        
        # Face 2
        for y in range(3):
            for x in range(3):
                temp = []
                temp.append((x,y,3))
                temp.append((x+1,y,3))
                temp.append((x+1,y+1,3))
                temp.append((x,y+1,3))
                self.sticker.append(temp)
        
        # Face 3
        for y in range(3):
            for x in range(3):
                temp = []
                temp.append((x,0,y))
                temp.append((x+1,0,y))
                temp.append((x+1,0,y+1))
                temp.append((x,0,y+1))
                self.sticker.append(temp)

        #Face 4
        for y in range(3):
            for x in range(3):
                temp = []
                temp.append((3,3-y,x))
                temp.append((3,3-y,x+1))
                temp.append((3,2-y,x+1))
                temp.append((3,2-y,x))
                self.sticker.append(temp)
        
        # Face 5
        for y in range(3):
            for x in range(3):
                temp = []
                temp.append((0,3-y,3-x))
                temp.append((0,3-y,2-x))
                temp.append((0,2-y,2-x))
                temp.append((0,2-y,3-x))
                self.sticker.append(temp)

    def update_color(self):
        self.sticker_color = []
        for i in range(6):
            for j in range(3):
                for k in range(3):
                    self.sticker_color.append(self.color[self.rubiks.cube[i][j][k]])
        #self.frame.add_collection3d(Poly3DCollection([sticker], facecolors=self.color[self.rubiks.cube[0][y][x]], edgecolors='black'))

    def update(self):

        self.update_color()

        self.collection_polygone.set_facecolor(self.sticker_color)  #Changement de la couleur de chaque polygone
        plt.pause(0.01)
        





