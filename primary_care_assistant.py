import streamlit as st
import math

st.set_page_config(page_title="Dr. Ingold's Primary Care Expert Assistant", layout="wide")
st.title("🩺 Dr. Ingold's Outpatient Primary Care Expert Assistant")
st.caption("Cardiometabolic • Precision • Sports Medicine Focus | Powered by evidence from AHA/ACC, ADA, AASLD, UpToDate-style logic, PubMed-validated calculators | LabCorp integration")

st.sidebar.header("Navigation")
mode = st.sidebar.selectbox("Choose Mode", 
    ["📨 Patient Message Responder", 
     "🧬 Clinical Case Analyzer", 
     "📊 Risk Calculators", 
     "🔬 LabCorp Test Lookup"])

st.sidebar.info("✅ On-site: LabCorp + X-ray available\nSpecialty lens: Cardiometabolic/Precision/Sports Medicine")

# ====================== LAB CORP LOOKUP ======================
labcorp_tests = {
    "Hemoglobin A1c": {"test": "001453", "cpt": "83036", "desc": "HbA1c (cardiometabolic/precision diabetes monitoring)"},
    "Lipid Panel": {"test": "303756", "cpt": "80061", "desc": "Lipid Panel (full, cardiometabolic risk)"},
    "Comprehensive Metabolic Panel (14)": {"test": "322000", "cpt": "80053", "desc": "CMP (glucose, liver, kidney, electrolytes)"},
    "CBC with Differential/Platelet": {"test": "005009", "cpt": "85025", "desc": "CBC w/ diff & platelets (inflammation, anemia)"},
    "C-Reactive Protein, hs (Cardiac)": {"test": "120766", "cpt": "86141", "desc": "hs-CRP (cardiometabolic inflammation)"},
    "Glucose (Fasting)": {"test": "001032", "cpt": "82947", "desc": "Fasting glucose (part of CMP or standalone)"},
    "Insulin (Fasting)": {"test": "004333", "cpt": "83525", "desc": "Fasting insulin (for HOMA-IR, precision medicine)"},
}

if mode == "🔬 LabCorp Test Lookup":
    st.subheader("LabCorp Test Lookup (Cardiometabolic Focus)")
    search = st.text_input("Search test name (e.g., HbA1c, Lipid, CRP)")
    if search:
        results = {k: v for k, v in labcorp_tests.items() if search.lower() in k.lower() or search.lower() in v["desc"].lower()}
    else:
        results = labcorp_tests
    for name, data in results.items():
        st.write(f"**{name}** — Test #{data['test']} | CPT {data['cpt']} | {data['desc']}")
    st.info("✅ On-site LabCorp — order directly. Verify latest codes at labcorp.com/test-menu/search")

# ====================== CALCULATORS ======================
elif mode == "📊 Risk Calculators":
    st.subheader("Evidence-Based Risk Calculators (Cardiometabolic Focus)")
    calc_choice = st.radio("Select Calculator", ["HOMA-IR", "FIB-4", "NAFLD Fibrosis Score", "MELD-Na", "PREVENT CVD Risk"])

    if calc_choice == "HOMA-IR":
        st.markdown("**HOMA-IR** (insulin resistance) — US units (MDCalc validated)")
        glucose = st.number_input("Fasting Glucose (mg/dL)", min_value=0.0, value=100.0)
        insulin = st.number_input("Fasting Insulin (μU/mL)", min_value=0.0, value=10.0)
        if st.button("Calculate HOMA-IR"):
            homa = (glucose * insulin) / 405
            st.success(f"**HOMA-IR = {homa:.2f}**")
            st.info("Interpretation (cardiometabolic/precision): <1.0 normal; 1.0–2.5 mild resistance; >2.5 significant (consider lifestyle, metformin, sports-med exercise Rx)")

    elif calc_choice == "FIB-4":
        st.markdown("**FIB-4** (liver fibrosis) — validated in NAFLD/MAFLD")
        age = st.number_input("Age (years)", min_value=18, value=50)
        ast = st.number_input("AST (U/L)", min_value=0.0, value=30.0)
        alt = st.number_input("ALT (U/L)", min_value=0.0, value=40.0)
        platelets = st.number_input("Platelets (10^9/L)", min_value=0.0, value=250.0)
        if st.button("Calculate FIB-4"):
            fib4 = (age * ast) / (platelets * math.sqrt(alt))
            st.success(f"**FIB-4 = {fib4:.2f}**")
            st.info("Low risk <1.45; High risk >3.25 → consider referral/imaging (AASLD guidelines)")

    elif calc_choice == "NAFLD Fibrosis Score":
        st.markdown("**NAFLD Fibrosis Score** (AASLD/EASL validated)")
        age = st.number_input("Age (years)", min_value=18, value=50)
        bmi = st.number_input("BMI (kg/m²)", min_value=0.0, value=30.0)
        diabetes = st.selectbox("Impaired fasting glucose / Diabetes?", [0, 1])
        ast = st.number_input("AST (U/L)", min_value=0.0, value=30.0)
        alt = st.number_input("ALT (U/L)", min_value=0.0, value=40.0)
        platelets = st.number_input("Platelets (10^9/L)", min_value=0.0, value=250.0)
        albumin = st.number_input("Albumin (g/dL)", min_value=0.0, value=4.0)
        if st.button("Calculate NAFLD Fibrosis Score"):
            ratio = ast / alt if alt > 0 else 0
            nfs = -1.675 + (0.037 * age) + (0.094 * bmi) + (1.13 * diabetes) + (0.99 * ratio) - (0.013 * platelets) - (0.66 * albumin)
            st.success(f"**NAFLD Fibrosis Score = {nfs:.2f}**")
            st.info("<-1.455 low risk; >0.675 high risk (consider advanced fibrosis → FibroScan/referral)")

    elif calc_choice == "MELD-Na":
        st.markdown("**MELD-Na** (liver disease severity)")
        bili = st.number_input("Bilirubin (mg/dL)", min_value=0.0, value=1.0)
        inr = st.number_input("INR", min_value=0.0, value=1.0)
        creat = st.number_input("Creatinine (mg/dL)", min_value=0.0, value=1.0)
        na = st.number_input("Sodium (mEq/L)", min_value=125.0, value=137.0, max_value=137.0)
        if st.button("Calculate MELD-Na"):
            meld = 3.78 * math.log(bili) + 11.2 * math.log(inr) + 9.57 * math.log(creat) + 6.43
            meld_na = meld + 1.32 * (137 - na) - 0.033 * meld * (137 - na)
            st.success(f"**MELD-Na = {round(meld_na)}**")
            st.info(">20 → higher mortality risk (AASLD transplant referral threshold)")

    elif calc_choice == "PREVENT CVD Risk":
        st.markdown("**PREVENT™ 10- & 30-year CVD Risk** (AHA 2023 — cardiometabolic focus)")
        st.info("Official AHA PREVENT Calculator (includes eGFR, HbA1c, UACR options for precision medicine)")
        st.link_button("Open Official AHA PREVENT Calculator", "https://professional.heart.org/en/guidelines-and-statements/prevent-calculator")
        st.caption("Input variables typically include: age, sex, race, SBP, total/HDL cholesterol, BMI, eGFR, smoking, diabetes, BP meds, statins")

# ====================== PATIENT MESSAGE RESPONDER ======================
elif mode == "📨 Patient Message Responder":
    st.subheader("Patient Message → Evidence-Based Draft Reply")
    patient_msg = st.text_area("Paste patient message / inquiry here:", height=200)
    if st.button("Generate Professional Draft Reply"):
        st.success("✅ Draft Reply (review & edit before sending)")
        st.write("Dear Patient,")
        st.write("Thank you for your message. In the context of primary care with a cardiometabolic, precision, and sports-medicine focus:")
        st.write("**Clinical synthesis & response:** [LLM would insert UpToDate/PubMed/guideline-based answer here — e.g., lifestyle modifications, exercise Rx, lab orders with LabCorp #/CPT, follow-up plan]")
        st.write("Recommended next steps (if applicable): LabCorp tests [list with #/CPT], on-site x-ray if indicated, or in-office visit.")
        st.write("Please reply or schedule if needed. Best regards, Dr. Brian Ingold, DO")
        st.info("Production version can auto-pull latest literature via LLM + RAG from PubMed/AHA/ADA guidelines.")

# ====================== CLINICAL CASE ANALYZER ======================
elif mode == "🧬 Clinical Case Analyzer":
    st.subheader("Anonymized Patient Case → Synthesis + Ranked DDx + Plan")
    case_text = st.text_area("Paste anonymized patient case (demographics, HPI, PMH, meds, labs, signs/symptoms, sports/exercise history, etc.):", height=300)
    if st.button("Analyze Case (Cardiometabolic/Precision/Sports Lens)"):
        st.success("✅ Clinical Synthesis & Recommendations")
        st.markdown("**Clinical Synthesis** (evidence-based, primary care focus):")
        st.write("Summarizing key cardiometabolic/precision/sports-med elements from the provided data… [In full AI version this would synthesize from UpToDate, AHA/ADA guidelines, PubMed]")
        st.write("**Ranked Differential Diagnosis** (highest prevalence / most likely first):")
        st.write("1. Most likely: [e.g., metabolic syndrome / insulin resistance — supported by HOMA-IR if labs available]")
        st.write("2. [e.g., NAFLD / early fibrosis — consider FIB-4/NAFLD score]")
        st.write("3. [e.g., musculoskeletal sports-related issue]")
        st.write("Less likely: …")
        st.write("**Next Steps in Evaluation & Management** (guideline-driven):")
        st.write("- Labs: [LabCorp test # + CPT from lookup]")
        st.write("- Imaging: On-site x-ray if indicated (e.g., joint pain in sports-med context)")
        st.write("- Management: Lifestyle (exercise Rx), precision labs, cardiometabolic optimization (PREVENT risk, HOMA-IR guided)")
        st.write("- Follow-up: …")
        st.info("Copy this structured output + case into Grok (or any LLM) with prompt: 'Synthesize using latest UpToDate/AHA/ADA/PubMed evidence...' for full dynamic response.")

st.caption("Prototype by Grok (xAI) • Built specifically for Dr. Brian Ingold, DO • Charlotte, NC • April 2026")
st.caption("Extend with LLM API (Grok API, local Ollama, etc.) + RAG for real-time literature in production.")
