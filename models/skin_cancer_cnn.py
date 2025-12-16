import tensorflow as tf
from tensorflow.keras.layers import *
from tensorflow.keras.models import Model

def build_model():
    inp = Input(shape=(224,224,3))
    x = Conv2D(32,3,activation="relu")(inp)
    x = MaxPooling2D()(x)
    x = Conv2D(64,3,activation="relu")(x)
    x = MaxPooling2D()(x)
    x = Conv2D(128,3,activation="relu")(x)
    x = MaxPooling2D()(x)
    x = Flatten()(x)
    x = Dense(256, activation="relu")(x)
    out = Dense(1, activation="sigmoid")(x)
    model = Model(inp, out)
    model.compile("adam","binary_crossentropy",["accuracy"])
    return model

model = build_model()
model.summary()
