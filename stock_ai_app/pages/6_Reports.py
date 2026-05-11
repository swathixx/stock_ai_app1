import streamlit as st

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()
import streamlit as st
import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import styles
from reportlab.lib.units import inch
from reportlab.platypus import TableStyle
from reportlab.lib.pagesizes import letter
import os

# ---------------- AUTH CHECK ---------------- #
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()

st.title("📄 Portfolio Reports")

if "portfolio" not in st.session_state or not st.session_state.portfolio:
    st.info("No portfolio data available.")
    st.stop()

df = pd.DataFrame(st.session_state.portfolio)

df["Investment"] = df["Quantity"] * df["Buy Price"]
df["Current Value"] = df["Quantity"] * df["Current Price"]
df["Profit / Loss"] = df["Current Value"] - df["Investment"]

st.dataframe(df, use_container_width=True)

total_investment = df["Investment"].sum()
total_value = df["Current Value"].sum()
total_pl = df["Profit / Loss"].sum()

st.markdown("---")
st.write(f"💰 Total Investment: ${round(total_investment,2)}")
st.write(f"📊 Current Value: ${round(total_value,2)}")
st.write(f"📈 Total Profit/Loss: ${round(total_pl,2)}")

# ---------------- PDF GENERATION ---------------- #

def generate_pdf(dataframe):

    file_path = "portfolio_report.pdf"
    doc = SimpleDocTemplate(file_path, pagesize=letter)
    elements = []

    styles_obj = styles.getSampleStyleSheet()
    elements.append(Paragraph("Portfolio Report", styles_obj["Title"]))
    elements.append(Spacer(1, 0.5 * inch))

    table_data = [dataframe.columns.tolist()] + dataframe.values.tolist()

    table = Table(table_data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
        ('GRID', (0,0), (-1,-1), 1, colors.black)
    ]))

    elements.append(table)
    elements.append(Spacer(1, 0.5 * inch))

    elements.append(Paragraph(f"Total Investment: ${round(total_investment,2)}", styles_obj["Normal"]))
    elements.append(Paragraph(f"Current Value: ${round(total_value,2)}", styles_obj["Normal"]))
    elements.append(Paragraph(f"Total Profit/Loss: ${round(total_pl,2)}", styles_obj["Normal"]))

    doc.build(elements)

    return file_path


if st.button("📥 Download PDF Report"):

    pdf_path = generate_pdf(df)

    with open(pdf_path, "rb") as file:
        st.download_button(
            label="Click here to download",
            data=file,
            file_name="Portfolio_Report.pdf",
            mime="application/pdf"
        )
