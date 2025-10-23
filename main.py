
from keras import *

model = keras.Sequential()
model.add(keras.layers.Dense(units=3, input_shape=[1]))
model.add(keras.layers.Dense(units=64))
model.add(keras.layers.Dense(units=1))

entre = [1,2,3,4,5]
sorti = [2,4,6,8,10]

model.compile(loss='mean_squared_error', optimizer='adam')
model.fit(x=entre, y=sorti, epochs=1000)

while True:
    x = input("enter number:")
    print('prediction = ' + str(model.predict([x])))