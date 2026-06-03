# i.MX93 YOLO26n NPU Deployment Project

This repository contains production-ready assets and deployment scripts optimized specifically for the **NXP i.MX93 Freedom Board** hardware platform.

---

## 🛠️ Required Hardware & System Environment

To run this model at maximum edge speed, the physical target board must meet the following system prerequisites:

* **Target Hardware:** NXP FRDM-IMX93 Evaluation Board.
* **Processor Architecture:** Dual Arm Cortex-A55 cores + Arm Ethos-U65 microNPU (0.5 TOPS).
* **Operating System (The Image):** Official NXP Linux Demo Image built via the Yocto Project (BSP Version 6.1 or newer).
* **NPU Hardware Driver:** The native driver module `libethosu_delegate.so` must be present on the filesystem at `/usr/lib/libethosu_delegate.so`.

---

## 📦 Required Software Libraries (Python Stack)

The system image must have the following lightweight deployment packages installed. These come pre-installed in the default NXP eIQ Linux Demo image:

1. **`python3`** (Version 3.10 or newer) - The core script interpreter runtime.
2. **`tflite_runtime`** (With Ethos-U Delegate support) - The engine that hooks into the hardware accelerator gates.
3. **`numpy`** - Handles high-speed multi-dimensional pixel arrays.
4. **`opencv-python` (`cv2`)** - Processes input image files, handles resizing, and manages visual bounding boxes.

---

## 📂 Repository Contents

* `yolo26n_strict_int8_vela.tflite`: The compiled, fully-quantized INT8 neural network model asset. **96.5% of its layers map directly to the NPU gates.**
* `deploy.py`: The deployment execution script that loads the model via the NPU delegate, converts images to signed INT8, and runs inference.
* `README.md`: System requirement documentation.

---

## 🚀 Deployment Instructions on the Board

Once you boot into the i.MX93 board terminal, execute the following commands to pull and run the system:

```bash
# 1. Clone the deployment workspace
git clone https://github.com/sanakkiyank-dotcom/VVDN_workspace.git
cd VVDN_workspace

# 2. Drop a verification image into the folder named 'test_input.jpg'

# 3. Run the model on the NPU hardware accelerator
python3 deploy.py
```
