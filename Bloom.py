import cv2
import numpy as np
import sys
INPUT_IMAGE =  'Wind Waker GC.bmp'
def main ():
    
    img = cv2.imread (INPUT_IMAGE, cv2.IMREAD_COLOR)
    
    if img is None:
        print ('Erro abrindo a imagem.\n')
        sys.exit ()

    img = img.astype (np.float32) / 255
    row, col, cor =img.shape


    img_bright=np.zeros((row, col,cor))


    for y in range(row):
        for x in range(col):
            if(np.any(img[y, x] > 0.7 ) )  :
                img_bright[y][x][0] = img[y][x][0]
                img_bright[y][x][1] = img[y][x][1]
                img_bright[y][x][2] = img[y][x][2]
            else:
                  img_bright[y][x] = 0  
    
    cv2.imshow("LEgal", img_bright)
    cv2.waitKey(0)
    imgBlur1 = cv2.GaussianBlur(img_bright,(0,0),4.0)
   

    imgBlur2 = cv2.GaussianBlur(img_bright,(0,0),8.0)
    

    imgBlur3 = cv2.GaussianBlur(img_bright,(0,0),16.0)
   

    imgBlur4 = cv2.GaussianBlur(img_bright,(0,0),32.0)
    imgFullBlurG = imgBlur1+imgBlur2+imgBlur3+imgBlur4
    
    imgFullBlurG=np.where(imgFullBlurG> 1.0, 1.0, imgFullBlurG)
    imgFullBlurG =cv2.clip(imgFullBlurG)
    imgFinalG = 0.8*img + 0.2*imgFullBlurG

    imgBlur1M1 = cv2.blur(img_bright,(9,9))
    imgBlur1M2 = cv2.blur(imgBlur1M1,(9,9))
    imgBlurFM1 = cv2.blur(imgBlur1M2,(9,9))


    imgBlur1M21 = cv2.blur(img_bright,(11,11))
    imgBlur1M22 = cv2.blur(imgBlur1M21,(11,11))
    imgBlurFM2 = cv2.blur(imgBlur1M22,(11,11))
  

    imgBlur1M31 = cv2.blur(img_bright,(35,35))
    imgBlur1M32 = cv2.blur(imgBlur1M31,(35,35))
    imgBlurFM3 = cv2.blur(imgBlur1M32,(35,35)) 
  

    imgBlur1M41 = cv2.blur(img_bright,(47,47))
    imgBlur1M42 = cv2.blur(imgBlur1M41,(47,47))
    imgBlurFM4 = cv2.blur(imgBlur1M42,(47,47))

    imgFullBlurM = imgBlurFM1 + imgBlurFM2 + imgBlurFM3 + imgBlurFM4
    
    imgFullBlurM=np.where(imgFullBlurM> 1.0, 1.0, imgFullBlurM)

    imgFinalM = 0.8*img + 0.2*imgFullBlurM
    
    print(np.min(imgFinalM))

    cv2.imshow("Gaussian", imgFinalG)
    cv2.imshow("Media", imgFinalM)
    cv2.waitKey(0)
    cv2.imwrite("BloomG.png",imgFinalG*255)
    cv2.imwrite("BloomM.png",imgFinalM*255)


if __name__ == '__main__':
    main ()     