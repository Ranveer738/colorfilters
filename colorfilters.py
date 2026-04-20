import cv2

def apply(image,filtertype):
    x=image.copy()
    if filtertype=='red_tint':
        x[:,:,1]=0
        x[:,:,0]=0
    elif filtertype=='blue_tint':
        x[:,:,2]=0
        x[:,:,1]=0
    elif filtertype=='green_tint':
        x[:,:,0]=0
        x[:,:,2]=0
    elif filtertype=='increased_red':
        x[:,:,2]=cv2.add(x[:,:,2],50)
    elif filtertype=='decreased_blue':
        x[:,:,0]=cv2.subtract(x[:,:,0],50)
    return x 
m="example (1).jpg"
image=cv2.imread(m)
if image is None:
    print("error,image not found")
else:
    filtertype='original'
    print("press the following keys to apply the follwoing filters")
    print("r-red_tint")
    print("d-decreasedblue")
    print("i-increasedred")
    print("b-blue_tint")
    print("g-green_tint")
    print("q-quit")
    while True:
        filterimage=apply(image,filtertype)
        cv2.imshow("filtered image",filterimage)
        key=cv2.waitKey(0) & 0xFF
        if key==ord('r'):
            filtertype="red_tint"
        elif key==ord('b'):
            filtertype="blue_tint"
        elif key==ord('g'):
            filtertype="green_tint"
        elif key==ord('d'):
            filtertype="decreased_blue"
        elif key==ord('i'):
            filtertype="increased_red"
        elif key==ord('q'):
            exit()
        else:
            print("invalid key")
cv2.destroyAllWindows()

    








