# i.MX93 YOLO26n NPU Deployment Project
This repository contains the production-ready files for the NXP i.MX93 Freedom Board.
* `yolo26n_strict_int8_vela.tflite`: Compiled NPU Model (96.5% optimization score)
* `deploy.py`: Execution script utilizing the `libethosu_delegate.so` driver.
