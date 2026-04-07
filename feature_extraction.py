from Bio import SeqIO

def extract_features(fasta_file):

    genome_seq = ""

    for record in SeqIO.parse(fasta_file,"fasta"):
        genome_seq += str(record.seq)

    genome_length = len(genome_seq)

    g = genome_seq.count("G")
    c = genome_seq.count("C")

    gc_content = (g+c)/genome_length

    return genome_length,gc_content