paternal_members = [
    "Eve Talis",
    "John Doe",
    "Lisa Brown",
    "Tom Smith",
    "Alan Doe",
    "Jane Doe",
    "Fred Smith",
    "Mary Doe",
    "John Smith",
    "Ana Smith"
]
maternal_members = [
    "Ada West",
    "Md Ali",
    "Mary Jones",
    "Tom Blake",
    "Ana Ali",
    "Theo Blake",
    "Greta Blake",
    "Ned Bloom",
    "Mary Blaker",
    "John Bloom"
]




# list of all maternal members
def get_maternal_members():


   return maternal_members

# print(get_maternal_members())


# List of all members in the paternal family tree
def get_paternal_members():

   return paternal_members
# if __name__ == "__main__":
#    members = get_paternal_members()
#    print("Paternal Family Members:")
#    for member in members:
#        print(member)
# components for getting members
def get_branch(branch):
    return branch
#
paternal_members = get_branch(paternal_members)
# print(paternal_members)

maternal_members = get_branch(maternal_members)
# print(maternal_members)

def all_members():
    merge_branch = paternal_members + maternal_members
    print(merge_branch)

all_members()