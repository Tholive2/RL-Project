import src.rubiks as ru
import src.cube_3d as c3
import time



obj = ru.rubiks()
#obj.scramble()
cube3d = c3.cube_3d(obj)
time.sleep(3)
#obj.scramble()
cube3d.update()

while True:
    input("Test")
#obj.jouer()
    
#obj.scramble()




