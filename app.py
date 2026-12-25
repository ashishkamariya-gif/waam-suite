import math
import streamlit as st

st.set_page_config(page_title="WAAM-Suite", page_icon="🧰", layout="wide")

st.title("WAAM-Suite")
st.subheader("Open-source engineering toolkit for Wire Arc Additive Manufacturing")
st.info("Prototype v0.3 — image segmentation is experimental. Verify all calculations and detected boundaries against calibrated microscopy and experimental measurements before engineering use.")

st.markdown("""
WAAM-Suite currently includes a process-energy and deposition calculator, a measured-bead geometry estimator, and an experimental image-based bead geometry analyzer.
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



st.divider()

# ---------------------------------------------------------------------
# MODULE 3: IMAGE-BASED BEAD GEOMETRY
# ---------------------------------------------------------------------
st.header("Module 3 — Image-Based Bead Geometry Analysis")
st.markdown("""
Upload a polished cross-section image. This prototype uses grayscale thresholding
to identify the bead region above the original substrate surface. You must calibrate
the image and verify the detected boundary before using the measurements.
""")

uploaded_image = st.file_uploader(
    "Upload bead cross-section image",
    type=["png", "jpg", "jpeg", "tif", "tiff", "bmp"],
    key="bead_cross_section_upload"
)

if uploaded_image is not None:
    try:
        import cv2
        import numpy as np
        from PIL import Image
        import matplotlib.pyplot as plt

        pil_image = Image.open(uploaded_image).convert("RGB")
        image_rgb = np.array(pil_image)
        image_gray = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2GRAY)
        image_height, image_width = image_gray.shape

        st.caption(f"Image dimensions: {image_width} pixels wide × {image_height} pixels high.")
        st.image(image_rgb, caption="Uploaded cross-section image", use_container_width=True)

        st.subheader("3.1 Image calibration")
        cal1, cal2 = st.columns(2)
        with cal1:
            pixels_per_mm = st.number_input(
                "Calibration (pixels per mm)",
                min_value=0.001, value=100.0, step=1.0, format="%.3f",
                help="Determine this from the microscope scale bar. Example: a 1 mm scale bar spanning 100 pixels means 100 pixels/mm.",
                key="image_pixels_per_mm"
            )
        with cal2:
            substrate_y = st.number_input(
                "Substrate reference line — Y coordinate (pixels)",
                min_value=1, max_value=max(1, image_height - 1),
                value=max(1, min(image_height - 1, int(image_height * 0.70))),
                step=1,
                help="Enter the image row corresponding to the original top surface of the substrate. Pixel coordinates start at the top-left corner; Y increases downward.",
                key="image_substrate_y"
            )

        st.subheader("3.2 Segmentation settings")
        seg1, seg2 = st.columns(2)
        with seg1:
            threshold = st.slider(
                "Grayscale threshold",
                min_value=0, max_value=255, value=100, step=1,
                help="Adjust until the bead region is selected while the surrounding background is excluded.",
                key="bead_threshold"
            )
        with seg2:
            bead_tone = st.selectbox(
                "Bead appearance",
                ["Darker than background", "Brighter than background"],
                key="bead_tone"
            )

        st.caption("The algorithm searches above the substrate reference line and selects the largest connected threshold region. If the detected region includes background or misses part of the bead, adjust the threshold and reference line.")

        if pixels_per_mm > 0 and 0 < int(substrate_y) < image_height:
            if bead_tone == "Darker than background":
                binary = (image_gray < threshold).astype("uint8")
            else:
                binary = (image_gray > threshold).astype("uint8")

            # Only analyze the region above the original substrate surface.
            analysis_mask = np.zeros_like(binary, dtype="uint8")
            analysis_mask[:int(substrate_y), :] = binary[:int(substrate_y), :]

            # Remove isolated noise and close small gaps in the detected boundary.
            kernel = np.ones((3, 3), np.uint8)
            cleaned = cv2.morphologyEx(analysis_mask, cv2.MORPH_OPEN, kernel)
            cleaned = cv2.morphologyEx(cleaned, cv2.MORPH_CLOSE, kernel)

            count, labels, stats, centroids = cv2.connectedComponentsWithStats(cleaned, connectivity=8)

            if count <= 1:
                st.warning("No bead region was detected. Try changing the grayscale threshold, bead appearance, or substrate reference line.")
            else:
                component_areas = stats[1:, cv2.CC_STAT_AREA]
                largest_label = 1 + int(np.argmax(component_areas))
                component_area_px = int(stats[largest_label, cv2.CC_STAT_AREA])
                x0 = int(stats[largest_label, cv2.CC_STAT_LEFT])
                y0 = int(stats[largest_label, cv2.CC_STAT_TOP])
                bbox_width_px = int(stats[largest_label, cv2.CC_STAT_WIDTH])
                bbox_height_px = int(stats[largest_label, cv2.CC_STAT_HEIGHT])

                # Reject tiny selections that are likely image noise.
                if component_area_px < 10 or bbox_width_px < 2 or bbox_height_px < 2:
                    st.warning("The detected region is too small to measure reliably. Adjust the threshold or inspect the image quality.")
                else:
                    scale_sq = pixels_per_mm ** 2
                    actual_area_mm2 = component_area_px / scale_sq
                    actual_width_mm = bbox_width_px / pixels_per_mm
                    actual_height_mm = (int(substrate_y) - y0) / pixels_per_mm
                    actual_volume_100mm_cm3 = actual_area_mm2 * 100.0 / 1000.0

                    overlay = image_rgb.copy()
                    component_mask = (labels == largest_label).astype("uint8") * 255
                    contours, _ = cv2.findContours(component_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
                    cv2.drawContours(overlay, contours, -1, (255, 0, 0), 2)
                    cv2.line(overlay, (0, int(substrate_y)), (image_width - 1, int(substrate_y)), (0, 255, 0), 2)

                    st.subheader("3.3 Detected bead boundary")
                    st.image(
                        overlay,
                        caption="Red: detected bead boundary. Green: user-defined original substrate reference line.",
                        use_container_width=True
                    )

                    st.subheader("3.4 Image-derived results")
                    out1, out2, out3 = st.columns(3)
                    out1.metric("Detected cross-sectional area", f"{actual_area_mm2:.3f} mm²")
                    out2.metric("Detected bead width", f"{actual_width_mm:.3f} mm")
                    out3.metric("Detected reinforcement height", f"{actual_height_mm:.3f} mm")

                    out4, out5 = st.columns(2)
                    out4.metric("Estimated bead volume per 100 mm", f"{actual_volume_100mm_cm3:.4f} cm³")
                    out5.metric("Detected bead pixels", f"{component_area_px:,}")

                    st.markdown("**Calculation basis**")
                    st.latex(r"A_{\mathrm{image}} = \frac{N_{\mathrm{bead\ pixels}}}{S^2}")
                    st.latex(r"W = \frac{W_{\mathrm{pixels}}}{S}")
                    st.latex(r"H = \frac{Y_{\mathrm{substrate}} - Y_{\mathrm{top}}}{S}")
                    st.caption("S is the calibration in pixels/mm. The area is calculated from the number of selected pixels, not from a parabolic or elliptical profile assumption.")

                    csv_text = (
                        "Parameter,Value,Unit\n"
                        f"Image width,{image_width},pixels\n"
                        f"Image height,{image_height},pixels\n"
                        f"Calibration,{pixels_per_mm},pixels/mm\n"
                        f"Substrate reference Y,{int(substrate_y)},pixels\n"
                        f"Grayscale threshold,{threshold},0-255\n"
                        f"Detected area,{actual_area_mm2:.6f},mm^2\n"
                        f"Detected width,{actual_width_mm:.6f},mm\n"
                        f"Detected reinforcement height,{actual_height_mm:.6f},mm\n"
                        f"Volume per 100 mm,{actual_volume_100mm_cm3:.6f},cm^3\n"
                    )
                    st.download_button(
                        "Download image-analysis results (CSV)",
                        data=csv_text,
                        file_name="waam_bead_image_analysis.csv",
                        mime="text/csv"
                    )

                    st.warning("""
                    **Manual validation required:** This prototype selects the largest connected region after thresholding.
                    It can misidentify pores, etched phases, scratches, scale bars, background, or substrate features as bead pixels.
                    The area is only meaningful when the bead is correctly isolated and the substrate reference line is accurate.
                    Compare the overlay with the original micrograph before accepting any result.
                    """)
        else:
            st.warning("Enter a valid calibration and substrate reference line.")
    except Exception as exc:
        st.error(f"Could not analyze this image: {exc}")
else:
    st.info("Upload a clear cross-section image to begin. For best results, use a well-focused image with a visible bead–substrate boundary and a microscope scale bar.")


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
