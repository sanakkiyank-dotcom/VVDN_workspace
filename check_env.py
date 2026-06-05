import sys
import subprocess
import os

# Define the libraries we need to inspect
required_libraries = ['numpy', 'opencv-python', 'tflite-runtime']

print("==================================================")
print("🔍 STARTING SYSTEM ENVIRONMENT CHECK FOR i.MX93 NPU")
print("==================================================\n")

# 1. First, check if the critical hardware NPU driver file physically exists
npu_driver_path = '/usr/lib/libethosu_delegate.so'
if os.path.exists(npu_driver_path):
    print(f"✅ NPU Driver Found: {npu_driver_path}")
else:
    print(f"⚠️  WARNING: {npu_driver_path} not detected on filesystem!")
    print("   (Ensure you are running the official NXP Yocto Linux Image)\n")

print("-" * 50)

# 2. Check and bootstrap Python library dependencies
for lib in required_libraries:
    try:
        # Try to import the module silently
        __import__(lib)
        print(f"✅ Library Found: {lib}")
    except ImportError:
        print(f"❌ Library Missing: {lib}")
        print(f"   🔄 Attempting to automatically install {lib} via pip...")
        
        try:
            # Execute pip install inside the system terminal
            subprocess.check_call([sys.executable, "-m", "pip", "install", lib])
            print(f"   🎉 SUCCESS: {lib} installed successfully!\n")
        except Exception as e:
            print(f"   ⛔ FAILED to install {lib}. Error details: {e}")
            print("   Please check your internet connection or run: pip3 install " + lib + "\n")

print("-" * 50)
print("🏁 Environment check complete. You can now execute: python3 deploy.py")
print("==================================================")
