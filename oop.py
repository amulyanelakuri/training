class Product:
	def __init__(self, name, working=True):
		self.name = name
		self.working = working

	def test(self):
		# Simulated test result; no physical hardware is tested here.
		return "passed" if self.working else "failed"


class Vendor:
	def __init__(self, name):
		self.name = name
		self.products = []

	def add_product(self, product):
		self.products.append(product)

	def complain(self, owner, product, description):
		if product not in self.products:
			raise ValueError("The vendor does not sell this product")
		owner.receive_complaint(self, product, description)


class Owner:
	def __init__(self, name):
		self.name = name
		self.vendors = []
		self.complaints = []

	def add_vendor(self, vendor):
		self.vendors.append(vendor)

	def receive_complaint(self, vendor, product, description):
		if vendor not in self.vendors:
			raise ValueError("Vendor is not registered")
		self.complaints.append((vendor, product, description))

	def test_products(self):
		print(f"{self.name} product testing:")
		for vendor in self.vendors:
			for product in vendor.products:
				print(f"{vendor.name} - {product.name}: {product.test()}")

	def show_complaints(self):
		print("\nComplaints:")
		for vendor, product, description in self.complaints:
			print(f"{vendor.name} - {product.name}: {description}")


if __name__ == "__main__":
	owner = Owner("Cisco")
	router_vendor = Vendor("Vendor 1")
	switch_vendor = Vendor("Vendor 2")
	laptop_vendor = Vendor("Vendor 3")

	router = Product("Router")
	switch = Product("Switch", working=False)
	laptop = Product("Laptop")

	for vendor, product in ((router_vendor, router), (switch_vendor, switch),
							(laptop_vendor, laptop)):
		vendor.add_product(product)
		owner.add_vendor(vendor)

	switch_vendor.complain(owner, switch, "Switch is not working")
	owner.show_complaints()
	owner.test_products()
