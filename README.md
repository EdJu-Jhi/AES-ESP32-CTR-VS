AES-ESP32 Performance Analysis

Overview

This repository contains the implementation, experimental data, and analysis of AES-128 and AES-256 performance on an ESP32 microcontroller with hardware cryptographic acceleration.

The study evaluates encryption and decryption performance under different configurations, focusing on execution time and throughput.

Full documentation is available in the /docs directory.


Hardware Configuration

ESP32 WROOM-32 microcontroller
AES hardware cryptographic acceleration enabled
Communication via ESP-NOW / Wi-Fi
Execution time measured in microseconds

Summary of Findings

AES-128 shows lower execution time compared to AES-256
Larger block size (32 bytes) improves throughput efficiency
Hardware acceleration reduces performance differences between AES-128 and AES-256
Initial executions show a warm-up effect in timing measurements

Full Report

Detailed methodology, statistical analysis, and results are available in:

/docs/INFORME.pdf

Purpose

This project is part of an experimental evaluation of cryptographic performance in embedded IoT systems.

Author

Research project focused on IoT security and embedded cryptography.
