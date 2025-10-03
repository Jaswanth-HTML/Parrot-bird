class Parrot:
    #Class atribute
    species = "bird"

    #istance atribute
    def __init__(self, name, age):
        self.name = name
        self.age = age

#instantiate the Parrot class
blu = Parrot("Blu", 10)
jay = Parrot("Jay", 15)

#access the class atributes
print("Blu is a {}".format(blu.species))
print("Jay is a {}".format(jay.species))

#access the instance atributes
print("{} is {} years old".format(blu.name, blu.age))
print("{} is {} years old".format(jay.name, jay.age))