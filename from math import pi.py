from math import pi
print ('does this file work')
r = int(input("Enter the radius of the circle here: "))
area = pi * r*2
print (area)

def happy_birthday (name):
    print (f'happy birthday, {name}!')

def job_description(name, job):
    print(f"My name is {name}, I work as a {job}")

print(happy_birthday('abi'))
print(happy_birthday('gail'))

print(job_description('Abi','SRE'))

    