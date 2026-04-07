import streamlit as st
from Bio import SeqIO
from predict import predict_resistance
import io
import pandas as pd
import matplotlib.pyplot as plt



st.title("Antibiotic Resistance Predictor")

uploaded = st.file_uploader("Upload bacterial genome (FASTA)", type=["fasta","fa","fna"])

if uploaded is not None:

    fasta_io = io.StringIO(uploaded.getvalue().decode("utf-8"))

    genome_sequences = []

    for record in SeqIO.parse(fasta_io, "fasta"):
        genome_sequences.append(str(record.seq))

    genome = "".join(genome_sequences)

    st.success("Genome uploaded successfully")

    # ✅ FIX: compute features directly (no file re-parsing)
    length = len(genome)
    gc = (genome.count("G") + genome.count("C")) / length * 100 if length > 0 else 0

    st.write("Genome length:", length)
    st.write("GC Content:", gc)

    prediction = predict_resistance(length, gc)
    st.write("Predicted Resistance:", prediction)

    st.header("Searching for Antibiotic Resistance Genes...")

    resistance_genes = []

    for record in SeqIO.parse("resistance_genes.fasta", "fasta"):
        gene_seq = str(record.seq)

        if gene_seq[:20] in genome:   # simple matching
            resistance_genes.append(record.id)

    if len(resistance_genes) > 0:

        df = pd.DataFrame(resistance_genes, columns=["Detected Resistance Gene"])

        st.subheader("Detected Resistance Genes")
        st.dataframe(df)

        gene_counts = df["Detected Resistance Gene"].value_counts()

        fig, ax = plt.subplots()
        gene_counts.plot(kind="bar", ax=ax)

        st.pyplot(fig)

    else:
        st.warning("No resistance genes detected")