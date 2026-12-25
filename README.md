# WAAM-Suite

**An open-source engineering toolkit for Wire Arc Additive Manufacturing (WAAM).**

WAAM-Suite is a Python-based, web-accessible engineering toolkit developed to support researchers, students, and manufacturing engineers working in Wire Arc Additive Manufacturing (WAAM).

The project brings together engineering calculations and image-based bead geometry analysis in a simple, interactive interface built with Streamlit.

**Live application:** https://waam-suite-7vwwu5y9wgkvadxcapb4xc.streamlit.app/

**GitHub repository:** https://github.com/ashishkamariya-gif/waam-suite

## Project objectives

- Provide accessible engineering calculators for WAAM.
- Make calculation methods, equations, and assumptions transparent.
- Support preliminary analysis of deposition and bead geometry.
- Provide an accessible starting point for computational tools in WAAM research and manufacturing.

## Current features

### 1. Process Energy and Deposition Calculator

Calculates and estimates:

- Arc power.
- Arc energy per unit length.
- Net heat input using user-defined thermal efficiency.
- Theoretical wire mass feed rate.
- Estimated deposited mass rate using user-defined deposition efficiency.

The calculator displays the relevant equations and calculation assumptions.

### 2. WAAM Bead Geometry Analyzer

Estimates bead geometry using user-defined bead width and height.

Available idealized bead profiles:

- Parabolic.
- Elliptical.
- Rectangular.

Outputs include:

- Estimated bead cross-sectional area.
- Width-to-height ratio.
- Estimated deposited volume per unit length.
- Estimated bead mass per unit length using material density.

### 3. Image-Based Bead Geometry Analysis

Provides a basic image-processing approach for analyzing WAAM bead cross-sections.

Features include:

- Uploading cross-sectional images.
- Image calibration using a known scale.
- User-defined substrate reference line.
- Grayscale threshold-based bead segmentation.
- Visualization of the detected bead boundary.
- Estimation of bead area, width, and reinforcement height.
- Estimated deposited volume.
- CSV export of analysis results.

The image-processing results should be visually inspected and compared with independent measurements before engineering use.

## Technology stack

- Python
- Streamlit
- OpenCV
- NumPy
- Pillow
- Matplotlib

## Accessing the application

WAAM-Suite is deployed using Streamlit Community Cloud.

Open the application directly:

https://waam-suite-7vwwu5y9wgkvadxcapb4xc.streamlit.app/

No local Python installation is required to use the deployed application.

## Running locally

For users who want to run or modify the project locally:

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project directory.
4. Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

5. Start the application:

```bash
streamlit run app.py
```

## Engineering considerations and limitations

WAAM-Suite is an open-source prototype intended for preliminary engineering calculations and analysis.

- Calculated outputs depend on the accuracy of input parameters and units.
- Thermal efficiency and deposition efficiency are user-defined assumptions.
- Idealized bead profiles are approximations and may not represent actual deposited geometries.
- Image-based segmentation can be affected by image quality, contrast, scale calibration, and substrate identification.
- Image-processing measurements require independent verification.

The application is not a substitute for experimental characterization, welding procedure qualification, or engineering judgment.

## Open-source contribution

Contributions, suggestions, and feedback from the WAAM research and manufacturing community are welcome.

Users are encouraged to open GitHub issues to report bugs, suggest improvements, or discuss potential contributions.

For calculation-related contributions, please provide:

- Governing equation and reference.
- Input and output units.
- Assumptions and limitations.
- An example test case with expected results.

## License

This project is distributed under the MIT License. See [LICENSE](LICENSE) for details.

## Author

**Ashish Yadav**

WAAM | Wire Arc Additive Manufacturing | Process Engineering | Additive Manufacturing Research

---

*WAAM-Suite is an evolving open-source project. Feedback and contributions are welcome.*
