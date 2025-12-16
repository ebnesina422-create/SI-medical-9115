import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

model = Sequential([
    LSTM(128, return_sequences=True, input_shape=(500,1)),
    LSTM(64),
    Dense(5, activation="softmax")
])

model.compile("adam","categorical_crossentropy",["accuracy"])
model.summary()
