import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

ax = plt.figure().add_subplot(projection='3d')

# un sticker = un carré de 4 sommets (x, y, z)
sticker = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]
ax.add_collection3d(Poly3DCollection([sticker], facecolors='red', edgecolors='black'))

ax.set_xlim(0, 3); ax.set_ylim(0, 3); ax.set_zlim(0, 3)
plt.show()