my_dict = {'name': 'Rajab', 'school': 'KIU', 'age': '23'}
print(my_dict)
print(len(my_dict))
my_dict.update({"Hobby": "Football"})
print(my_dict)
my_dict["gender"] = "male"
print(my_dict)
print(my_dict["age"])

del my_dict["name"]
print(my_dict)

my_dict.pop('age')
print(my_dict)
