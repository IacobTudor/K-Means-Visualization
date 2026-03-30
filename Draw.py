import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D

class Draw:
    def __init__(self):
        self.fig, self.ax = plt.subplots()
        plt.ion()
        pass

    def DrawPoints(self, Points, PointColors, Centroids, CentroidColors, Changes):
        self.ax.clear()
        for i in range(len(Points)):
            EdgeCol=(PointColors[i][0]*0.4,PointColors[i][1]*0.4,PointColors[i][2]*0.4)
            circle = Circle((Points[i][0], Points[i][1]), 1.5, facecolor=PointColors[i], edgecolor=EdgeCol, linewidth=0.5)
            self.ax.add_patch(circle)

        for i in range(len(Centroids)):
            size=3
            EdgeCol=(CentroidColors[i][0]*0.4, CentroidColors[i][1]*0.4,CentroidColors[i][2]*0.4)
            x=Centroids[i][0]-size/2
            y=Centroids[i][1]-size/2
            rect=Rectangle((x, y), size, size, facecolor=CentroidColors[i], edgecolor=EdgeCol, linewidth=0.5)
            self.ax.add_patch(rect)

        self.ax.set_aspect('equal')
        plt.xlim(0, 100)
        plt.ylim(0, 100)

        plt.draw()
        plt.pause(0.5)

        for i in range(len(Changes)):
            x_values=[Changes[i][0][0],Changes[i][1][0]]
            y_values=[Changes[i][0][1],Changes[i][1][1]]
            color=Changes[i][2]
            line=Line2D(x_values, y_values, color=color, linewidth=1)
            self.ax.add_line(line)

        plt.draw()
        plt.pause(0.5)

    def Ready(self):
        plt.ioff()
        plt.show()