import math
import streamlit as st

st.set_page_config(page_title="WAAM-Suite", page_icon="🧰", layout="wide")

st.title("WAAM-Suite")
st.subheader("Open-source engineering toolkit for Wire Arc Additive Manufacturing")
st.info("Prototype v0.1.1 — verify all calculations against your process, material data, and applicable standards before engineering use.")

st.markdown("""
This prototype provides transparent calculations for arc power, arc energy, estimated net heat input,
theoretical wire mass feed rate, and estimated deposited mass rate.
""")

st.header("1. Process inputs")
c1, c2, c3 = st.columns(3)
with c1:
    current = st.number_input("Welding current (A)", min_value=0.0, value=225.0, step=5.0)
with c2:
    voltage = st.number_input("Arc voltage (V)", min_value=0.0, value=24.0, step=0.5)
with c3:
    travel_speed = st.number_input("Travel speed (mm/min)", min_value=0.0, value=300.0, step=10.0)

c4, c5, c6 = st.columns(3)
with c4:
    wire_diameter = st.number_input("Wire diameter (mm)", min_value=0.0, value=1.2, step=0.1)
with c5:
    wire_feed_speed = st.number_input("Wire feed speed (m/min)", min_value=0.0, value=2.5, step=0.1)
with c6:
    density = st.number_input("Wire density (g/cm³)", min_value=0.0, value=7.85, step=0.05)

c7, c8 = st.columns(2)
with c7:
    thermal_efficiency = st.number_input("Assumed thermal efficiency (%)", min_value=0.0, max_value=100.0, value=80.0, step=1.0)
with c8:
    deposition_efficiency = st.number_input("Assumed deposition efficiency (%)", min_value=0.0, max_value=100.0, value=95.0, step=1.0)

st.header("2. Calculated results")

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

st.header("3. Equations and unit conventions")
st.latex(r"P = \frac{VI}{1000} \quad [\mathrm{kW}]")
st.latex(r"E_{\mathrm{arc}} = \frac{VI \times 60}{v \times 1000} \quad [\mathrm{kJ/mm}]")
st.latex(r"E_{\mathrm{net}} = E_{\mathrm{arc}} \times \frac{\eta_{\mathrm{thermal}}}{100}")
st.latex(r"A_{\mathrm{wire}} = \frac{\pi d^2}{4} \quad [\mathrm{mm^2}]")
st.latex(r"\dot{m}_{\mathrm{wire}} = A_{\mathrm{wire}} \times v_f \times 60 \times \rho \times 10^{-6} \quad [\mathrm{kg/h}]")
st.latex(r"\dot{m}_{\mathrm{deposited}} = \dot{m}_{\mathrm{wire}} \times \frac{\eta_{\mathrm{deposition}}}{100}")

st.markdown("""
Here, **d** is wire diameter in mm, **v** is travel speed in mm/min, **v_f** is wire feed speed in mm/min,
and **ρ** is density in g/cm³. The factor \(10^{-6}\) converts mm³ to cm³ and grams to kilograms.
""")

st.header("4. Important limitations")
st.markdown("""
- Thermal efficiency is an assumed input; it depends on process, equipment, transfer mode, and measurement method.
- Deposition efficiency is different from thermal efficiency and accounts for material losses such as spatter and fume.
- The present version does not model transient heat flow, bead shape, dilution, interpass temperature, or microstructure.
- For pulsed, tandem, CMT, and other specialized WAAM variants, average electrical power may require time-resolved voltage/current measurement.
- Record the measurement method, material, process mode, and assumptions with experimental data.
- Validate calculations and assumptions before using results for engineering decisions or publications.
""")

st.divider()
st.caption("WAAM-Suite is an independent open-source project. Contributions, issue reports, and validation datasets are welcome.")
