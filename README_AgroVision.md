# AgroVision – Edge AI Smart Agriculture Monitoring System

## Overview
AgroVision is an Edge AI-powered smart agriculture monitoring system designed to assist farmers in detecting plant diseases and automating irrigation without requiring an internet connection.

The system runs completely offline on a Raspberry Pi 4 and integrates Computer Vision, Machine Learning, IoT sensors, and automation technologies to improve crop health and water management.

## Problem Statement
Farmers often experience significant crop losses due to diseases that remain undetected until advanced stages. Most existing disease detection solutions rely on cloud-based processing, requiring continuous internet connectivity which is often unavailable in rural areas.

AgroVision addresses this challenge by bringing Artificial Intelligence directly to the farm through an affordable edge-computing solution.

## Key Features
- Real-time plant disease detection using YOLOv8
- Completely offline operation
- Soil moisture monitoring
- Temperature and humidity monitoring
- Automatic irrigation control
- Real-time LCD status display
- Treatment recommendations for detected diseases

## Hardware Components
- Raspberry Pi 4
- Pi Camera Module
- Soil Moisture Sensor
- DHT11 Sensor
- Relay Module
- LCD Display

## Software Stack
- Python
- OpenCV
- YOLOv8
- RPi.GPIO
- SMBus / LCDPCF8574
- Raspberry Pi OS

## Workflow
1. Camera captures plant image.
2. OpenCV preprocesses image.
3. YOLOv8 detects disease.
4. Disease and confidence are displayed.
5. Treatment suggestion is shown.
6. Soil moisture is monitored.
7. Pump starts below 40% moisture.
8. Pump stops above 70% moisture.
9. Temperature and humidity are updated.
10. LCD displays system status.

## Dataset
PlantVillage Dataset
- 50,000+ images
- 38 disease classes

## Future Enhancements
- AI accelerator support
- Remote monitoring dashboard
- More disease classes
- Mobile application

## Technologies Used
Python, YOLOv8, OpenCV, Raspberry Pi, IoT Sensors, Edge Computing, Machine Learning.

## Author
Praneeth
