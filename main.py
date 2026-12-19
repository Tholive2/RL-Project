import src.rubiks as ru
import src.cube_3d as c3
import time



cube = ru.rubiks()

#obj.scramble()
cube3d = c3.cube_3d(cube)
cube.give_3d(cube3d)
cube.scramble()

#cube.solve_after_scramble()

cube.jouer()

cube3d.show_final()

#obj.scramble()




