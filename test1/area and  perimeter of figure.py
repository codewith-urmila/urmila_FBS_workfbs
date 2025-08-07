length=int(input("enter a length of rectangle : "))
breadth=int(input("enter a breadth of rectangle :"))
radius=int(input("enter  a radius of circle: "))
perimeterr=length+2*breadth
perimeterc=1/2*(2*3.14*radius)
perimeter=perimeterr+perimeterc

arear=length*breadth
areac=(1/2)*(3.14*radius*radius)
area=arear+areac
print("perimeter of given figure is :", perimeter)
print(" area of given figure is :", area)