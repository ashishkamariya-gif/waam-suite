# WAAM-Suite

**An open-source engineering toolkit for Wire Arc Additive Manufacturing (WAAM).**

WAAM-Suite aims to provide accessible, transparent, and reproducible computational tools for WAAM researchers, students, and manufacturing engineers.

## Current status

**Prototype v0.1** — initial WAAM engineering calculator.

### Current features

- Arc power calculation
- Arc energy per unit length
- Estimated net heat input using a user-specified thermal efficiency
- Theoretical wire mass feed rate
- Estimated deposited mass rate using a user-specified deposition efficiency
- Visible equations and assumptions

### Planned modules

1. WAAM process calculator
2. Bead geometry and image analysis
3. Experimental data management and visualization
4. Design of experiments (DOE), response surface methodology (RSM), and ANOVA
5. Process parameter optimization
6. Thermal history analysis
7. Multilayer deposition planning
8. Functionally graded material (FGM) composition and wire-feed planning

## Run locally

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Start the app:

   ```bash
   streamlit run app.py
   ```

## Engineering notes

All results depend on the correctness of input data, units, and assumptions. Thermal efficiency and deposition efficiency are separate quantities. The user must supply defensible values for the process under study.

This prototype is an engineering calculation aid, not a welding procedure specification, process qualification, or substitute for experimental validation. Validate equations, assumptions, and outputs before using them for engineering decisions or publications.

## Contributing

Contributions are welcome. Please open an issue before substantial changes so that the proposed feature, assumptions, and validation approach can be discussed.

When contributing calculations, include:
- Equation and reference
- Input/output units
- Assumptions and applicable process range
- A test case with independently checked expected results

## License

MIT License. See [LICENSE](LICENSE).
