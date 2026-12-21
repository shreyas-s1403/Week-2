import json

CUSTOMERS = [
	{"name": "Arun", "city": "Chennai", "spend": 1200},
	{"name": "Priya", "city": "Bengaluru", "spend": 800},
	{"name": "Kiran", "city": "Chennai", "spend": 450},
	{"name": "Meena", "city": "Hyderabad", "spend": 900},
	{"name": "Rahul", "city": "Bengaluru", "spend": 300},
]


def spend_by_city(path):
	try:
		with open(path,"r",encoding="utf-8") as file:
			customers=json.load(file)
	except FileNotFoundError:
		print(f"Error: file not found: {path}")
		return {}
	except json.JSONDecodeError:
		print(f"Error: invalid JSON in file: {path}")
		return {}

	totals = {}
	for customer in customers:
		city=customer["city"]
		totals[city]=totals.get(city, 0) + customer["spend"]

	return dict(sorted(totals.items(), key=lambda item: item[1], reverse=True))


if __name__ == "__main__":
	with open("customers.json", "w", encoding="utf-8") as file:
		json.dump(CUSTOMERS, file, indent=2)
	spend_city = spend_by_city("customers.json")
	print(spend_city)
