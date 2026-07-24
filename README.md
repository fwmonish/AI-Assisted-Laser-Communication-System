# AI-Assisted Laser Communication System

An interdisciplinary project developed by Electronics & Communication Engineering (ECE) and Artificial Intelligence & Machine Learning (AIML) students at BMS Institute of Technology and Management (BMSIT&M).

## Overview

The AI-Assisted Laser Communication System demonstrates real-time wireless audio transmission using Free Space Optical (FSO) communication combined with Artificial Intelligence for speech recognition and multilingual translation.

Audio is transmitted through an intensity-modulated laser beam, received by a BPW34 photodiode, amplified using an LM386 audio amplifier, and processed through a Python-based AI pipeline for live transcription and translation.

---

## Project Objectives

- Demonstrate low-cost laser-based wireless communication
- Enable real-time speech-to-text conversion
- Provide multilingual translation support
- Bridge Electronics, Communication, and Artificial Intelligence domains
- Develop a complete hardware-software integrated prototype

---

## System Architecture

### Hardware Layer

**Transmitter (TX Unit)**

- Audio Source (Laptop AUX Output)
- Laser Modulation Circuit
- 650nm Laser Diode Module

**Receiver (RX Unit)**

- BPW34 Photodiode
- RC Filtering Network
- LM386 Audio Amplifier
- Speaker Output
- TRRS Audio Interface to Laptop

### Software Layer

- PySide6 Graphical User Interface
- QThread-Based Background Processing
- AssemblyAI Streaming Speech Recognition
- Google Translator Integration (via deep-translator)
- Session Export and Logging

---

## Working Principle

1. Audio is played through the transmitter.
2. The laser diode intensity varies according to the audio signal.
3. The optical signal propagates through free space.
4. The BPW34 photodiode converts light variations into electrical signals.
5. The RC filter removes ambient light interference.
6. The LM386 amplifier recovers and amplifies the audio.
7. Audio is sent to a laptop through a TRRS interface.
8. AssemblyAI performs real-time speech recognition.
9. The translated text is generated using Google Translator.
10. Results are displayed through a live PySide6 GUI and can be exported as session logs.

---

## Software Features

### Real-Time Speech Recognition

- AssemblyAI Streaming API
- u3-rt-pro Speech Model
- Low-latency transcription

### Live Translation

Supported Languages:

- Hindi
- Kannada
- Spanish
- French
- German
- Japanese

### Responsive GUI

- Built using PySide6
- Multi-threaded architecture using QThread
- Separate Original and Translation panels
- Start/Stop controls
- Session export functionality

### Export System

- Timestamped text logs
- Local storage
- Session archival

---

## Technologies Used

### Programming

- Python 3

### GUI Framework

- PySide6 (Qt for Python)

### AI & NLP

- AssemblyAI Streaming API
- deep-translator
- Google Translator

### Audio Processing

- sounddevice
- NumPy

### Concurrency

- QThread
- PySide6 Signals & Slots

### Hardware

- BPW34 Photodiode
- LM386 Amplifier
- 650nm Laser Diode
- TRRS Audio Interface
- Speaker

---

## Project Screenshots

### Complete System Setup

<img width="4080" height="2288" alt="complete_system_setup jpg" src="https://github.com/user-attachments/assets/097a5912-e144-4901-a615-04d094beb474" />

### Transmitter Unit

<img width="4080" height="2288" alt="final_tx_unit_photo jpg" src="https://github.com/user-attachments/assets/f1ac835b-8f6a-47c5-b159-dd72cc9fb595" />

### Receiver Unit

<img width="4080" height="2288" alt="final_rx_unit_photo jpg" src="https://github.com/user-attachments/assets/86de89cf-dc8a-4bc5-bed2-14357cfa81d9" />

### GUI Interface

<img width="977" height="623" alt="gui interface" src="https://github.com/user-attachments/assets/94f38a4d-9c50-473b-86d2-e39361886730" />

---

## Future Improvements

- Dedicated optical enclosure for ambient light isolation
- Enhanced analog filtering stages
- Longer-distance field testing
- Real-time Text-to-Speech integration
- Edge AI deployment for offline operation
- PCB-based compact implementation

---

## Team Members

### Electronics & Communication Engineering (ECE)

**Monish Kumara A**  
USN: 1BY25EC097

### Artificial Intelligence & Machine Learning (AIML)

**Chaithya G S**  
USN: 1TD25AI018

**Sanchita Divakar**  
USN: 1BY25AI211

**Nayana G N**  
USN: 1BY25AI154

---

## Guide

**Dr. Lokesh R**  
Associate Professor  
Department of Physics  
BMS Institute of Technology and Management

**Prof. Ashwini S S**  
Assistant Professor  
Department of Artificial Intelligence & Machine Learning  
BMS Institute of Technology and Management


---

## Academic Information

**Institution:** BMS Institute of Technology and Management (BMSIT&M)

**Academic Year:** 2025–2029

**Project Type:** Interdisciplinary Project (IDP)

**Departments Involved:**

- Electronics & Communication Engineering (ECE)
- Artificial Intelligence & Machine Learning (AIML)

---

## Disclaimer

This project was developed for academic and educational purposes to demonstrate the integration of Free Space Optical Communication and Artificial Intelligence technologies. Performance may vary depending on environmental conditions, alignment accuracy, and hardware configuration.

---

## License

This repository is intended for academic demonstration and educational use.
