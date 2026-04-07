from Bio import SeqIO
from Bio.Seq import Seq

def detect_resistance_genes(genome_file, resistance_db):

    genome_seq = ""

    # Merge all contigs
    for record in SeqIO.parse(genome_file, "fasta"):
        genome_seq += str(record.seq)

    genome_seq = genome_seq.upper()
    genome_reverse = str(Seq(genome_seq).reverse_complement())

    detected = []

    for gene in SeqIO.parse(resistance_db, "fasta"):

        gene_seq = str(gene.seq).upper()

        # Check forward strand
        if gene_seq in genome_seq:
            detected.append(gene.id)

        # Check reverse strand
        elif gene_seq in genome_reverse:
            detected.append(gene.id)

    return detected