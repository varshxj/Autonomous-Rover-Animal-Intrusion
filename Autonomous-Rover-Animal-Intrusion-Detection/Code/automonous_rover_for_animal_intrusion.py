import cv2
import numpy as np
from picamera2 import Picamera2
from libcamera import Transform
import serial
import smbus2
import time
import RPi.GPIO as GPIO
import requests
import os
import BlynkLib

in1 = 17
in2 = 27
in3 = 22
in4 = 23
rain = 24
water = 5
GPIO.setmode(GPIO.BCM)
GPIO.setup(in1, GPIO.OUT)
GPIO.setup(in2, GPIO.OUT)
GPIO.setup(in3, GPIO.OUT)
GPIO.setup(in4, GPIO.OUT)
GPIO.setup(rain, GPIO.IN)
GPIO.setup(water, GPIO.OUT)

ser = serial.Serial('/dev/serial0', 9600, timeout=1)
ser.flush()

MPU6050_ADDR = 0x68
PWR_MGMT_1 = 0x6B
ACCEL_XOUT_H = 0x3B
GYRO_XOUT_H = 0x43

# Initialize I2C bus
bus = smbus2.SMBus(1)

# Wake up the MPU-6050
bus.write_byte_data(MPU6050_ADDR, PWR_MGMT_1, 0)
# Load MobileNet SSD model
net = cv2.dnn.readNetFromCaffe(
    "deploy.prototxt",
    "mobilenet_iter_73000.caffemodel"
)

CLASSES = ["background","aeroplane","bicycle","bird","boat","bottle","bus",
           "car","cat","chair","cow","diningtable","dog","horse","motorbike",
           "person","pottedplant","sheep","sofa","train","tvmonitor"]

# Animals we want to detect
ANIMALS = ["bird","cat","cow","dog","horse","sheep"]

# Start Picamera2
picam2 = Picamera2()

config = picam2.create_preview_configuration(
    main={"size": (640, 480), "format": "RGB888"},
    transform=Transform(hflip=1, vflip=1)   # 180° rotation
)

picam2.configure(config)
picam2.start()

#blynk configurations

token="your token"
#blynk = BlynkLib.Blynk(token)


#def blynk_connected():
#    print("Raspberry Pi Connected to New Blynk") 


def write(token,pin,value):
    api_url = "https://blr1.blynk.cloud/external/api/update?token="+token+"&"+pin+"="+value
    response = requests.get(api_url)
    if "200" in str(response):
        print("Value successfully updated")
    else:
        print("Could not find the device token or wrong pin format")

def read(token,pin):
    api_url = "https://blr1.blynk.cloud/external/api/get?token="+token+"&"+pin
    response = requests.get(api_url)
    return response.content.decode()
def notify(value):
    api_url = "https://blynk.cloud/external/api/logEvent?token=your_token="+value
    response = requests.get(api_url)
    return response.content.decode()
#mpu6050 reading code

def read_raw_data(addr):
    # Read two bytes of data from the given address
    high = bus.read_byte_data(MPU6050_ADDR, addr)
    low = bus.read_byte_data(MPU6050_ADDR, addr+1)
    value = (high << 8) | low
    # Convert to signed value
    if value > 32767:
        value -= 65536
    return value
def gyro() :
    
    accel_x = read_raw_data(ACCEL_XOUT_H)
    accel_y = read_raw_data(ACCEL_XOUT_H + 2)
    
    accel_x_scaled = accel_x / 16384.0
    accel_y_scaled = accel_y / 16384.0
    print("ax = ",accel_x_scaled)
    print("ay = ",accel_y_scaled)
    if((accel_x_scaled<-0.20 or accel_x_scaled >0.30)or(accel_y_scaled >0.20 or accel_y_scaled<-0.20)):
        notify("fall")
        time.sleep(2)
        data = ("Robot Fall")
        ser.write(data.encode())
        time.sleep(2)

def fr():
    
        GPIO.output(in1,GPIO.LOW)
        GPIO.output(in2,GPIO.HIGH)
        GPIO.output(in3,GPIO.LOW)
        GPIO.output(in4,GPIO.HIGH)
          
def ba():
    
        GPIO.output(in1,GPIO.HIGH)
        GPIO.output(in2,GPIO.LOW)
        GPIO.output(in3,GPIO.HIGH)
        GPIO.output(in4,GPIO.LOW)
        
def le():
    
        GPIO.output(in1,GPIO.LOW)
        GPIO.output(in2,GPIO.HIGH)
        GPIO.output(in3,GPIO.HIGH)
        GPIO.output(in4,GPIO.LOW)
def ri():

        GPIO.output(in1,GPIO.HIGH)
        GPIO.output(in2,GPIO.LOW)
        GPIO.output(in3,GPIO.LOW)
        GPIO.output(in4,GPIO.HIGH)
#main loop

while True:
    #blynk_connected()
    front = read(token,"V0");
    back = read(token,"V1");
    left = read(token,"V2");
    right = read(token,"V3");
    Mode = read(token,"V4");
    
    frame = picam2.capture_array()

    (h, w) = frame.shape[:2]

    blob = cv2.dnn.blobFromImage(
        frame,
        scalefactor=0.007843,
        size=(300,300),
        mean=127.5
    )

    net.setInput(blob)
    detections = net.forward()

    for i in range(detections.shape[2]):

        confidence = detections[0,0,i,2]

        if confidence > 0.5:

            idx = int(detections[0,0,i,1])
            label = CLASSES[idx]

            if label in ANIMALS:
                notify("animal")
                GPIO.output(water,GPIO.LOW)
                box = detections[0,0,i,3:7] * np.array([w,h,w,h])
                (startX,startY,endX,endY) = box.astype("int")

                text = f"{label}: {confidence:.2f}"
                time.sleep(1)
                data = ("Animal Detected")
                ser.write(data.encode())
                print(text)
                time.sleep(1)
                cv2.rectangle(frame,
                              (startX,startY),
                              (endX,endY),
                              (0,255,0),
                              2)

                cv2.putText(frame,
                            text,
                            (startX,startY-10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.5,
                            (0,255,0),
                            2)
                GPIO.output(water,GPIO.HIGH)
            
    cv2.imshow("Animal Detection", frame)
    
    gyro()
    
    if(Mode=="1"):
        print("Auto Mode")
        fr()
        time.sleep(1)
        le()
        time.sleep(1)

    else:
        if(front=="1"):
            print("forward");
            fr()
            time.sleep(1)
            
            GPIO.output(in1,GPIO.LOW)
            GPIO.output(in2,GPIO.LOW)
            GPIO.output(in3,GPIO.LOW)
            GPIO.output(in4,GPIO.LOW)
            
            
        elif(back=="1"):
            print("BAcK");
            ba()
            time.sleep(1)
            
            GPIO.output(in1,GPIO.LOW)
            GPIO.output(in2,GPIO.LOW)
            GPIO.output(in3,GPIO.LOW)
            GPIO.output(in4,GPIO.LOW)
        elif(left=="1"):
            print("LEFT");
            le()
            time.sleep(1)
            
            GPIO.output(in1,GPIO.LOW)
            GPIO.output(in2,GPIO.LOW)
            GPIO.output(in3,GPIO.LOW)
            GPIO.output(in4,GPIO.LOW)
        elif(right=="1"):
            print("RIGHT");
            ri()
            time.sleep(1)
            
            GPIO.output(in1,GPIO.LOW)
            GPIO.output(in2,GPIO.LOW)
            GPIO.output(in3,GPIO.LOW)
            GPIO.output(in4,GPIO.LOW)
        else:
            print("STOP");
            GPIO.output(in1,GPIO.LOW)
            GPIO.output(in2,GPIO.LOW)
            GPIO.output(in3,GPIO.LOW)
            GPIO.output(in4,GPIO.LOW)

    if(GPIO.input(rain) == 0):
        notify("rain")
        data = ("Rain Detected")
        ser.write(data.encode())
        print(data)
    if cv2.waitKey(1) & 0xFF == 27:
        break
    
cv2.destroyAllWindows()

