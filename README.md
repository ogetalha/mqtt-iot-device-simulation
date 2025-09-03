# IoT Device Simulator with MQTT

> **Work in Progress – For Personal Learning Only**  
> This project exists solely to help me understand MQTT and how IoT devices interact.  
> Not meant for production or real-world use.

---

## Summary

A simple simulator that lets me:

- Connect to an MQTT broker
- Simulate IoT devices (sensors/actuators)
- Publish and receive messages
- Experiment with device interactions safely
- Build my understanding of IoT messaging without real hardware

---

## Why MQTT?

MQTT is a lightweight messaging protocol for devices that need to talk efficiently, especially when:

- Bandwidth is limited
- Networks are unreliable
- Devices are battery-powered

In this setup:

- **Publisher**: Sends messages to a topic (`temperature/living-room`)  
- **Subscriber**: Listens for messages on topics of interest  
- **Broker**: Routes messages between publishers and subscribers  

---

## How I’m Building It

I break it into layers:

- **Connection Layer**: Handles the MQTT connection and errors  
- **Device Layer**: Each device type has its own behavior  
- **Message Layer**: Sending and receiving messages  
- **Logging Layer**: Keeps track of what happens during simulations  

I also focus on:

- Starting simple and iterating  
- Testing one thing at a time  
- Using classes for devices so logic is shared but behavior can differ  

---

## My Learning Path

1. **Connect to Broker** – Can I connect without crashing?  
2. **Send Messages** – Can I publish a simple message?  
3. **Receive Messages** – Can I subscribe and print incoming messages?  
4. **Device Abstraction** – Wrap logic in a “Thermometer” class, send readings periodically  
5. **Basic Tests** – Check that connections and messages work automatically  

---

## Quick Start

### Install Dependencies
```bash
pip install paho-mqtt pytest
