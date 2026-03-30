import random
from random import randint
import Draw
import math

class KMeans:
    def __init__(self,N,K):
        self._N = N
        self._K = K
        self._Points = []
        self._Centroids=[]
        self._CentroidColors=[]
        self._PointsColor=[]
        self._D = Draw.Draw()

    def RandGen(self):
        for i in range(self._N):
            self._Points.append([random.uniform(1.5,98.5),random.uniform(1.5,98.5)])
            self._PointsColor.append([0,0,0])
        viz = set()
        for i in range(self._K):
            x = randint(0,self._N-1)
            while x in viz:
                x = randint(0,self._N-1)
            viz.add(x)
            self._Centroids.append(self._Points[x])
            self._CentroidColors.append([randint(0,255)/255.0,randint(0,255)/255.0,randint(0,255)/255.0])

    def dist(self,p1,p2):
        return (p1[0]-p2[0])**2+(p1[1]-p2[1])**2

    def colors_close(self,c1, c2, tol=1e-6):
        return all(math.isclose(c1[i], c2[i], abs_tol=tol) for i in range(3))

    def Paint(self):
        Ch = []
        for i in range(self._N):
            al = 0
            for j in range(self._K):
                if self.dist(self._Points[i], self._Centroids[j])<self.dist(self._Points[i], self._Centroids[al]):
                    al=j
            if not self.colors_close(self._PointsColor[i],self._CentroidColors[al]):
                Ch.append([self._Points[i],self._Centroids[al],self._CentroidColors[al]])
            self._PointsColor[i]=self._CentroidColors[al]
        return Ch

    def Move(self):
        for i in range(self._K):
            sx = 0
            sy = 0
            nr = 0
            for j in range(self._N):
                if self._PointsColor[j] == self._CentroidColors[i]:
                    nr += 1
                    sx += self._Points[j][0]
                    sy += self._Points[j][1]
            self._Centroids[i] = [sx/nr,sy/nr]

    def Simulate(self, It):
        self.RandGen()
        Ch = self.Paint()
        self._D.DrawPoints(self._Points,self._PointsColor,self._Centroids,self._CentroidColors, Ch)
        for i in range(It):
            self.Move()
            Ch = self.Paint()
            self._D.DrawPoints(self._Points, self._PointsColor, self._Centroids, self._CentroidColors, Ch)
        self._D.Ready()