def remove_duplicates(items):
    unique = set(items)
    return list(unique)

ls =[1,2,2,3,3,3]
print(remove_duplicates(ls))