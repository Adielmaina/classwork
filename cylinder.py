#cylinder volume and surfacearea
import math
radius=int(input("enter radius of cylinder"))
height=float(input("enter height of cylinder"))
volume=math.pi*radius**2*height
surfacearea=math.pi*radius*(radius+height)
print("volume of cylinder is:",volume)
print("surfacearea of cylinder is:",surfacearea)

