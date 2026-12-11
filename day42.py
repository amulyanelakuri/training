class Cname:
	var = 120


obj1 = Cname()
obj2 = Cname()

print(obj1.var)  # 120
print(obj2.var)  # 120

# Assigning through an object creates an instance attribute.
obj1.var = "Data-1"

# Instances without their own var use the class attribute.
Cname.var = 230
print(obj2.var, obj1.var)  # 230 Data-1

obj2.var = "Data-2"
Cname.var = 350
obj3 = Cname()
print(obj1.var, obj2.var, obj3.var)  # Data-1 Data-2 350
