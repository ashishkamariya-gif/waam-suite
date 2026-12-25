import math
import streamlit as st

st.set_page_config(page_title="WAAM-Suite", page_icon="🧰", layout="wide")

st.title("WAAM-Suite")
st.subheader("Open-source engineering toolkit for Wire Arc Additive Manufacturing")
st.info("Prototype v0.2 — verify all calculations against your process, material data, and applicable standards before engineering use.")

st.markdown("""
WAAM-Suite currently includes a process-energy and deposition calculator and a measured-bead geometry analyzer.
It is an engineering calculation aid, not a process qualification tool.
""")

# ---------------------------------------------------------------------
# MODULE 1: PROCESS ENERGY AND DEPOSITION
# ---------------------------------------------------------------------
st.header("Module 1 — Process Energy and Deposition Calculator")

st.subheader("1.1 Process inputs")
c1, c2, c3 = st.columns(3)
with c1:
    current = st.number_input("Welding current (A)", min_value=0.0, value=225.0, step=5.0, key="current")
with c2:
    voltage = st.number_input("Arc voltage (V)", min_value=0.0, value=24.0, step=0.5, key="voltage")
with c3:
    travel_speed = st.number_input("Travel speed (mm/min)", min_value=0.0, value=300.0, step=10.0, key="travel_speed")

c4, c5, c6 = st.columns(3)
with c4:
    wire_diameter = st.number_input("Wire diameter (mm)", min_value=0.0, value=1.2, step=0.1, key="wire_diameter")
with c5:
    wire_feed_speed = st.number_input("Wire feed speed (m/min)", min_value=0.0, value=2.5, step=0.1, key="wire_feed_speed")
with c6:
    density = st.number_input("Wire density (g/cm³)", min_value=0.0, value=7.85, step=0.05, key="density")

c7, c8 = st.columns(2)
with c7:
    thermal_efficiency = st.number_input("Assumed thermal efficiency (%)", min_value=0.0, max_value=100.0, value=80.0, step=1.0, key="thermal_eff")
with c8:
    deposition_efficiency = st.number_input("Assumed deposition efficiency (%)", min_value=0.0, max_value=100.0, value=95.0, step=1.0, key="deposition_eff")

st.subheader("1.2 Calculated results")
if travel_speed > 0:
    arc_power_kw = current * voltage / 1000.0
    arc_energy_kj_per_mm = current * voltage * 60.0 / (travel_speed * 1000.0)
    net_heat_input = arc_energy_kj_per_mm * thermal_efficiency / 100.0

    wire_area_mm2 = math.pi * wire_diameter**2 / 4.0
    wire_feed_mm_min = wire_feed_speed * 1000.0
    wire_volume_cm3_h = wire_area_mm2 * wire_feed_mm_min * 60.0 / 1000.0
    theoretical_wire_mass_kg_h = wire_volume_cm3_h * density / 1000.0
    deposited_mass_kg_h = theoretical_wire_mass_kg_h * deposition_efficiency / 100.0

    r1, r2, r3 = st.columns(3)
    r1.metric("Arc power", f"{arc_power_kw:.3f} kW")
    r2.metric("Arc energy", f"{arc_energy_kj_per_mm:.4f} kJ/mm")
    r3.metric("Estimated net heat input", f"{net_heat_input:.4f} kJ/mm")

    r4, r5 = st.columns(2)
    r4.metric("Theoretical wire mass rate", f"{theoretical_wire_mass_kg_h:.3f} kg/h")
    r5.metric("Estimated deposited mass rate", f"{deposited_mass_kg_h:.3f} kg/h")

    st.caption("Arc energy is calculated from nominal electrical power divided by travel speed. Net heat input applies the user-entered thermal-efficiency assumption.")
    st.caption("Wire mass rate assumes a circular wire cross-section, constant wire feed, and the entered density. Deposited mass rate applies the user-entered deposition-efficiency assumption.")
else:
    st.warning("Enter a travel speed greater than zero to calculate energy per unit length.")

with st.expander("Module 1 equations and unit conventions"):
    st.latex(r"P = \frac{VI}{1000} \quad [\mathrm{kW}]")
    st.latex(r"E_{\mathrm{arc}} = \frac{VI \times 60}{v \times 1000} \quad [\mathrm{kJ/mm}]")
    st.latex(r"E_{\mathrm{net}} = E_{\mathrm{arc}} \times \frac{\eta_{\mathrm{thermal}}}{100}")
    st.latex(r"A_{\mathrm{wire}} = \frac{\pi d^2}{4} \quad [\mathrm{mm^2}]")
    st.latex(r"\dot{m}_{\mathrm{wire}} = A_{\mathrm{wire}} \times v_f \times 60 \times \rho \times 10^{-6} \quad [\mathrm{kg/h}]")
    st.latex(r"\dot{m}_{\mathrm{deposited}} = \dot{m}_{\mathrm{wire}} \times \frac{\eta_{\mathrm{deposition}}}{100}")
    st.markdown("Here, **d** is wire diameter in mm, **v** is travel speed in mm/min, **v_f** is wire feed speed in mm/min, and **ρ** is density in g/cm³.")

st.divider()

# ---------------------------------------------------------------------
# MODULE 2: BEAD GEOMETRY ANALYZER
# ---------------------------------------------------------------------
st.header("Module 2 — WAAM Bead Geometry Analyzer")
st.markdown("""
Enter bead width and height measured from a polished cross-section or validated image-analysis method.
The selected idealized profile is used to estimate cross-sectional area. Actual WAAM bead profiles may differ.
""")

g1, g2, g3 = st.columns(3)
with g1:
    bead_width = st.number_input("Measured bead width, W (mm)", min_value=0.0, value=8.0, step=0.1, key="bead_width")
with g2:
    bead_height = st.number_input("Measured bead height, H (mm)", min_value=0.0, value=3.0, step=0.1, key="bead_height")
with g3:
    profile = st.selectbox("Idealized cross-section profile", ["Parabolic", "Elliptical", "Rectangular"])
bead_density = st.number_input("Deposited material density (g/cm³)", min_value=0.0, value=7.85, step=0.05, key="bead_density")

profile_factors = {
    "Parabolic": 2.0 / 3.0,
    "Elliptical": math.pi / 4.0,
    "Rectangular": 1.0,
}
factor = profile_factors[profile]

if bead_width > 0 and bead_height > 0:
    bead_area = factor * bead_width * bead_height
    width_height_ratio = bead_width / bead_height
    volume_per_100mm = bead_area * 100.0  # mm^3
    volume_per_100mm_cm3 = volume_per_100mm / 1000.0
    bead_mass_per_m_g = bead_area * bead_density  # g/m, using density in g/cm^3
    bead_mass_per_m_kg = bead_mass_per_m_g / 1000.0

    st.subheader("2.1 Geometry results")
    m1, m2, m3 = st.columns(3)
    m1.metric("Estimated cross-sectional area", f"{bead_area:.3f} mm²")
    m2.metric("Width-to-height ratio (W/H)", f"{width_height_ratio:.3f}")
    m3.metric("Profile area factor", f"{factor:.4f}")

    m4, m5 = st.columns(2)
    m4.metric("Estimated bead volume per 100 mm", f"{volume_per_100mm_cm3:.3f} cm³")
    m5.metric("Estimated bead mass per metre", f"{bead_mass_per_m_kg:.4f} kg/m")

    st.subheader("2.2 Profile assumption")
    st.write(f"Selected profile: **{profile}**")
    if profile == "Parabolic":
        st.latex(r"A = \frac{2}{3}WH")
        st.caption("Assumes a symmetric parabolic cap with width W and height H.")
    elif profile == "Elliptical":
        st.latex(r"A = \frac{\pi}{4}WH")
        st.caption("Assumes the measured width and height are the full axes of an ellipse.")
    else:
        st.latex(r"A = WH")
        st.caption("Assumes a rectangular cross-section; this is a simple upper-bound geometric approximation for many convex bead profiles.")

    st.latex(r"R_{WH} = \frac{W}{H}")
    st.latex(r"V_{100} = A \times 100 \quad [\mathrm{mm^3}]")
    st.latex(r"m_{\mathrm{per\ metre}} = A \times \rho \quad [\mathrm{g/m}]")
else:
    st.warning("Enter bead width and bead height greater than zero to calculate geometry.")

with st.expander("How to measure bead width and height"):
    st.markdown("""
    - **Bead width (W):** maximum lateral width of the deposited bead in the cross-section.
    - **Bead height (H):** height above the original substrate surface, measured from the substrate reference line to the bead crown.
    - Use a calibrated optical microscope, profile measurement system, or validated image-analysis workflow.
    - Keep the measurement definition consistent across all samples and report the number of measurements and averaging method.
    - Do not include penetration below the original substrate surface in the reinforcement height.
    """)

st.warning("Geometry estimates depend on the selected idealized profile. For accurate area, use digitized cross-sectional boundaries or image-based integration. The module does not currently calculate dilution, penetration area, wetting angle, or multi-bead overlap.")

st.header("Important limitations")
st.markdown("""
- Thermal efficiency and deposition efficiency are user-entered assumptions, not universal constants.
- The bead geometry module estimates area from width and height using an idealized profile; it does not reconstruct the actual boundary.
- Bead shape can vary with process, material, torch orientation, transfer mode, substrate condition, and process parameters.
- The present version does not model transient heat flow, interpass temperature, residual stress, microstructure, dilution, or multi-layer geometry.
- Validate all inputs, equations, and assumptions against experimental measurements before engineering use or publication.
""")

st.divider()
st.caption("WAAM-Suite is an independent open-source project. Contributions, issue reports, and validation datasets are welcome.")
