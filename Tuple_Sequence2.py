Data = (10,20,30,40)

print(Data)

Data[0] = 11                # TypeError: 'tuple' object does not support item assignment 
Data[1] = 21

Data.append(50)                 #AttributeError: 'tuple' object has no attribute 'append'

print(Data)