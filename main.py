import cv2
import numpy as np

img = cv2.imread("jake.jpg")

if img is None:
    print("Erro: imagem não encontrada.")
    exit()

a, l = img.shape[:2]

razao = 20

na = a // razao
nl = l // razao

nova = np.zeros((a, l), dtype=np.uint8)
imgreduzida = np.zeros((na, nl), dtype=np.uint8)
imgampliada = np.zeros((a, l), dtype=np.uint8)


for x in range(a):
    for y in range(l):

        r = img[x, y][2]
        g = img[x, y][1]
        b = img[x, y][0]

        temp = r * 0.2 + g * 0.7 + b * 0.1
        nova[x, y] = temp

for x in range(na):
    for y in range(nl):

        temp = nova[x * razao, y * razao]
        imgreduzida[x, y] = temp

for x in range(na):
    for y in range(nl):

        pixel = imgreduzida[x, y]

        for i in range(razao):
            for j in range(razao):

                imgampliada[x * razao + i, y * razao + j] = pixel

cv2.imwrite("imagem_cinza.jpg", nova)
cv2.imwrite("imagem_reduzida.jpg", imgreduzida)
cv2.imwrite("imagem_ampliada.jpg", imgampliada)

print("Processo concluído!")