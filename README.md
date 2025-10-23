# 🖌️ Image Processing & Analysis

> 🧠 A GUI-based **image processing and analysis tool** developed in **Python** using **PyQt5** and **OpenCV**.
> Provides interactive operations such as rotation, resizing, histogram display/equalization, thresholding (manual & Otsu), spatial and frequency filtering, edge detection (Sobel, Laplacian, Roberts), morphological operations, segmentation (k-means, region growing), feature detection, and simple compression (Huffman/LZW/wavelets).

---

## 📘 Table of Contents

* Project Overview
* Objectives
* Features
* Supported Operations
* Technologies
* How to Run
* Future Improvements
* Contact

---

## 🧩 Project Overview

This project is a **mini-project for the Computer Vision module**.
It allows users to **load, display, manipulate, and analyze images** with an interactive GUI.

Key aspects:

* Image visualization in multiple formats
* Histogram analysis and equalization
* Filtering in spatial and frequency domains
* Edge detection and contour extraction
* Morphological operations and segmentation
* Detection of points of interest and image compression

---

## 🎯 Objectives

* Provide a **user-friendly GUI** for image processing.
* Implement **basic and advanced image analysis techniques**.
* Explore **computer vision algorithms** with practical applications.
* Enable experimentation with **image compression and feature detection**.

---

## ⚙️ Features

* 🖼️ Open images in multiple formats and save in different formats.
* 🔄 Image rotation and resizing (fixed size or percentage).
* 🖤 Display negative of an image.
* 🟦 Select regions manually (rectangle or free selection).
* ⚫ **Global binarization**: manual thresholding or Otsu algorithm.
* 📊 **Histogram operations**: display, stretch, and equalize grayscale and color images.
* 🌀 **Filtering**: Gaussian, mean, and median spatial filters; low-pass and high-pass frequency filters.
* ✂️ **Edge detection**: Gradient, Sobel, Robert, Laplacian.
* 🔧 **Morphological operations**: erosion, dilation, opening, closing, and morphological filtering.
* 🧩 **Segmentation**: region growing, region partitioning, k-means clustering.
* 📍 **Feature detection**: Hough transforms and other point-of-interest methods.
* 💾 **Image compression**: Huffman coding, LZW, wavelet-based.

---

## 🛠️ Technologies

| Category                        | Tools / Libraries                     |
| ------------------------------- | ------------------------------------- |
| **Programming Language**        | Python 3.x                            |
| **GUI**                         | PyQt5                                 |
| **Image Processing**            | OpenCV, scikit-image                  |
| **Numerical Computation**       | NumPy, Pandas                         |
| **Visualization**               | Matplotlib                            |
| **Machine Learning**            | scikit-learn                          |
| **Compression**                 | Custom implementations (Huffman, LZW) |

---

## 🖥️ How to Run

### Prerequisites

* Python 3.8+
* PyQt5
* OpenCV (`opencv-python`)
* NumPy, Pandas, Matplotlib, scikit-image, scikit-learn

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/abdessamad-chahbi/image-processing-analysis.git
cd image-processing-analysis

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the GUI
python main.py
```

The application GUI will open, allowing users to **load and process images interactively**.

---

## 🔮 Future Improvements

* Add **real-time video processing**.
* Implement **additional edge detection algorithms** (Canny, Laplacian of Gaussian).
* Add **interactive parameter tuning** for filters and morphological operations.
* Integrate **advanced compression techniques** and evaluation metrics.
* Add **batch image processing** support.

---

## 📬 Contact

- **Author:** Abdessamad Chahbi
- **GitHub:** [abdessamad-chahbi](https://github.com/abdessamad-chahbi)
- **Project URL:** [Image Processing & Analysis](https://github.com/abdessamad-chahbi/image-processing-analysis)
