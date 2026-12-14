
import streamlit as st
import requests

# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(
    page_title="RAG Document Ingestion",
    page_icon="📄",
    layout="wide"
)

st.title("📄 RAG Document Ingestion")
st.write(
    "Upload one or more PDF documents to process them "
    "through the document ingestion pipeline."
)

# -----------------------------
# Backend configuration
# -----------------------------
API_URL = "http://localhost:8000/api/documents/upload"

# -----------------------------
# PDF uploader
# -----------------------------
uploaded_files = st.file_uploader(
    "Choose PDF documents",
    type=["pdf"],
    accept_multiple_files=True,
    help="You can select multiple PDF files."
)

if uploaded_files:

    st.subheader("Selected documents")

    # Let the user choose which uploaded files to send
    selected_names = st.multiselect(
        "Select the PDFs you want to upload",
        options=[file.name for file in uploaded_files],
        default=[file.name for file in uploaded_files]
    )

    files_to_upload = [
        file for file in uploaded_files
        if file.name in selected_names
    ]

    # Display selected file details
    total_size = 0

    for pdf in files_to_upload:
        file_size = len(pdf.getvalue())
        total_size += file_size

        size_mb = file_size / (1024 * 1024)

        st.write(f"📄 **{pdf.name}** — {size_mb:.2f} MB")

    st.caption(
        f"{len(files_to_upload)} PDF(s) selected | "
        f"Total size: {total_size / (1024 * 1024):.2f} MB"
    )

    st.divider()

    # -----------------------------
    # Upload documents
    # -----------------------------
    if st.button(
        "Start Ingestion",
        type="primary",
        disabled=not files_to_upload
    ):

        files_payload = []

        for pdf in files_to_upload:
            files_payload.append(
                (
                    "files",
                    (
                        pdf.name,
                        pdf.getvalue(),
                        "application/pdf"
                    )
                )
            )

        try:
            with st.spinner(
                "Uploading documents to the ingestion service..."
            ):
                response = requests.post(
                    API_URL,
                    files=files_payload,
                    timeout=600
                )

            if response.status_code in (200, 201, 202):
                st.success("Documents submitted successfully!")

                try:
                    result = response.json()
                    st.subheader("Backend response")
                    st.json(result)

                except ValueError:
                    st.write(response.text)

            else:
                st.error(
                    f"Upload failed: HTTP {response.status_code}"
                )
                st.code(response.text)

        except requests.exceptions.ConnectionError:
            st.error(
                "Could not connect to the FastAPI backend. "
                "Please check whether the backend is running."
            )

        except requests.exceptions.Timeout:
            st.error(
                "The request timed out. The backend may still "
                "be processing your documents."
            )

        except requests.exceptions.RequestException as error:
            st.error(f"An error occurred: {error}")

else:
    st.info("Please select one or more PDF documents to begin.")
