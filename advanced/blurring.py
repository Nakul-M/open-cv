import cv2 as cv

img = cv.imread('/Users/nakulmahajan/Desktop/open_cv/pic.jpg')
cv.imshow('IMAGE', img)

## averaging
average = cv.blur(img, (3,3))
cv.imshow('Average Blur', average)

## think of cnn the kernal is sliding over the image and taking average of all the pixels

# Gaussian Blur.  this is more natural and powerful
gauss = cv.GaussianBlur(img, (3,3), 0)
cv.imshow('Gaussian Blur', gauss)

# Median Blur.    removes the noise 
median = cv.medianBlur(img, 3) # just an integer 
cv.imshow('Median Blur', median)

# Bilateral.   blur the image and retains the edges 
bilateral = cv.bilateralFilter(img, 10, 35, 25)
cv.imshow('Bilateral', bilateral)

cv.waitKey(0)