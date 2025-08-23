import tensorflow as tf

x = tf.constant([-1.0, 0.0, 1.0])
sigmoid = tf.nn.sigmoid(x)
print(sigmoid)
