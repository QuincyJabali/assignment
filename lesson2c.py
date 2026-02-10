#dictionary
person = {
    'firstname':'Quincy',

    'lastname': 'Jabali',
    'age' : 18,
    'favorite_color': ['Black','White'],
    'salary' : 1000

}

print(person)

# we use the key to access a value
print(person['age'])
print(person['salary'])


# update an existing value

person['age']= 12
print(person)

# creatin a new key value pair

person['id_number'] = 123456
print(person)


# daleting  a key value pair => we use the del keyword

del person['lastname']
print(person)