# Visual Cryptography Tool

## Overview
The **Visual Cryptography Tool** is an educational Python-based application that demonstrates the principles of visual cryptography. It provides an interactive interface for users to upload images, adjust parameters, and visualize the process of generating and reconstructing shares using visual cryptography techniques.

Visual cryptography is a fascinating field of cryptography that encodes an image into multiple shares. These shares are seemingly random images, but when stacked together, the original image is reconstructed. This tool is designed to teach and explore these concepts interactively.

---

## Features

- **Image Processing**: Upload your own images to experience the principles of visual cryptography firsthand.
- **Dynamic Share Generation**: Generate multiple shares from an image based on user-defined parameters.
- **Share Visualization**: View the generated shares side-by-side.
- **Reconstruction Demonstration**: See the original image reconstructed from the stacked shares.
- **Educational Insights**: Visualize the cryptographic process with dynamic graphs and histograms.

---

## Project Architecture
The project is structured as follows:

### Application Architecture

- **User Input**: Uploads an image using the interactive interface.
- **Image Processing**: The `visual_cryptography.py` module processes the image and generates shares.
- **Visualization**: The `visualization.py` module provides dynamic components to display shares and their reconstruction.
- **Utility Functions**: Common image-related utilities are in `image_utils.py`.

### Data Flow

1. **User Uploads Image** →
2. **Application Processes the Image** →
3. **Shares are Generated** →
4. **Shares and Reconstruction Visualized** →
5. **Shares Available for Download**.

---

## Setup Instructions

Follow these steps to set up the project:

### Prerequisites
Ensure you have the following installed:
- Python 3.8+
- A virtual environment manager (optional but recommended)

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/visual-cryptography-tool.git
   cd visual-cryptography-tool
   ```

2. Set up a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate # For Linux/macOS
   venv\Scripts\activate   # For Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application
1. Launch the interactive tool:
   ```bash
   python -m http.server
   ```
2. Open a web browser and navigate to:
   ```
   http://localhost:8000
   ```
3. Follow the on-screen instructions to upload an image and interact with the tool.

---

## Usage Instructions

### 1. Upload an Image
- Use the image upload field to select an image from your local computer.
- Supported formats: PNG, JPEG.

### 2. Set Number of Shares
- Specify the number of shares (minimum of two).

### 3. Generate Shares
- Click on the **Generate Shares** button to create the visual cryptography shares for the uploaded image.
- Generated shares will appear on the output section of the page.

### 4. Download Shares
- Click on the **Download All Shares** button to save the generated shares to your local device.

### 5. Reconstruct the Image
- Click on the **Reconstruct Image** button to stack the shares and reconstruct the original image.
- The reconstructed image will be displayed alongside the shares.

---

## Educational Content

### What is Visual Cryptography?
Visual Cryptography is a cryptographic technique that allows the encoding of a secret image into multiple shares. Each share appears as random noise, and no single share reveals any information about the original image. However, when all shares are stacked together, the original image is reconstructed without requiring any computer or mathematical computation. This method is useful for secure image sharing and authentication.

### How it Works
The process involves:
1. **Input Image Conversion**: Input images are first converted into black-and-white pixels.
2. **Share Generation**: The image is divided into multiple shares using random patterns. The XOR operation is applied to distribute the pixel values among the shares.
3. **Reconstruction**: The shares are stacked (superimposed) to reconstruct the original image.

### Key Concepts Demonstrated
- Cryptographic XOR Operation
- Image Processing
- Share Generation and Distribution
- Reconstruction
- Data Visualization of Cryptographic Processes

---

## Licensing Information

This project is licensed under the MIT License. See the LICENSE file in the repository for more details.

---

## Contributing

We welcome contributions to improve this tool! Feel free to:
- Submit bug reports and feature requests.
- Fork the repository and create pull requests.

---

## Acknowledgments

Special thanks to the open-source libraries that made this tool possible:
- [Pillow](https://python-pillow.org/)
- [NumPy](https://numpy.org/)
- [Matplotlib](https://matplotlib.org/)

---

## Contact

For any questions or feedback, feel free to reach out:
- **Email**: your-email@example.com
- **GitHub**: [your-username](https://github.com/your-username)

---

Enjoy exploring visual cryptography! 🚀