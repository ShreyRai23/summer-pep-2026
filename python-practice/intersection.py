# some_dict  = {'python': 'program', 'java': 'language'}
# another_dict = {'python': 'program', 'pearl': 'ship'}

# print("intersects"), filter(another_dict.__contains__, some_dict.keys())


new_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
new_list = [x+23 for x in new_list if x > 5]
for x in new_list:
    print(x)
    