# You have a list of your favourite marvel super heros.

fav_heros = ['spider man','thor','hulk','iron man','captain america']

# 1. Length of the list. 
print(len(fav_heros))

# 2. Add 'black panther' at the end of this list
fav_heros.append('black panther')
print(fav_heros)

# 3. You realize that you need to add 'black panther' after 'hulk', so remove it from the list first and then add it after 'hulk'
fav_heros.remove('black panther')
fav_heros.insert(3, 'black panther')
print(fav_heros)

# 4. Now you don't like thor and hulk because they get angry easily :)
# So you want to remove thor and hulk from list and replace them with doctor strange (because he is cool).
# Do that with one line of code.
fav_heros[1:3] = ['doctor strange']
print(fav_heros)

# 5. Sort the heros list in alphabetical order (Hint. Use dir() functions to list down all functions available in list)
fav_heros.sort()
print(fav_heros)