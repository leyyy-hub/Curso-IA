import numpy as np 

def det(matriz):
    d = matriz[0][0]*matriz[1][1] - matriz[1][0]*matriz[0][1]
    return d

ec1 = np.array([4, 3, 5])
ec2 = np.array([3, 2, 7])

def resolverSistema(arrEc1, arrEc2):
    mx = np.array([[arrEc1[2], arrEc1[1]], 
                   [arrEc2[2], arrEc2[1]]])

    my = np.array([[arrEc1[0], arrEc1[2]], 
                   [arrEc2[0], arrEc2[2]]])

    ms = np.array([[arrEc1[0], arrEc1[1]], 
                   [arrEc2[0], arrEc2[1]]])

    x = det(mx)/det(ms)

    y = det(my)/det(ms)

    resul = np.array([x, y])
    return resul

solucion = resolverSistema(ec1, ec2)
print(solucion)
print(4*ec1, 3*ec2, "=5")
print(3*ec1, 2*ec2, "=7")