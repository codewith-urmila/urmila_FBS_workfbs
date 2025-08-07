interior_area=int(input("enter a interior area : "))
interior_cost=int(input("enter a cost of interior area per sq :"))
exterior_area=int(input("enter a exterior area : "))
exterior_cost=int(input("enter a cost of exterior area per sq : "))
Interior_Cost=interior_area * interior_cost
Exterior_Cost=exterior_area * exterior_cost
total_cost=Interior_Cost+Exterior_Cost
print("interior cost of whole figure is : ",Interior_Cost)
print("exterior cost of whole figure is : ", Exterior_Cost)
print("total cost of whole figure is :", total_cost)