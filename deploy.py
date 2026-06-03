import numpy as np
import cv2
import tflite_runtime.interpreter as tflite

npu_driver = tflite.load_delegate('/usr/lib/libethosu_delegate.so')
interpreter = tflite.Interpreter(model_path='yolo26n_strict_int8_vela.tflite', experimental_delegates=[npu_driver])
interpreter.allocate_tensors()

input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

raw_image = cv2.imread('test_input.jpg')
resized_image = cv2.resize(raw_image, (640, 640))
input_data = np.expand_dims(resized_image.astype(np.int8), axis=0)

interpreter.set_tensor(input_details['index'], input_data)
interpreter.invoke()

output_data = interpreter.get_tensor(output_details['index'])
print("SUCCESS: NPU calculation complete! Raw matrices:", output_data)
