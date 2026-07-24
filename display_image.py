import argparse
import cv2
ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True,
	help="path to the image file")

args = vars(ap.parse_args())
image = cv2.imread(args["image"])
(h, w, d) = image.shape

print("w: {}, h: {}, d: {}".format(w, h, d))

cv2.imshow("Image", image)
cv2.waitKey(0)