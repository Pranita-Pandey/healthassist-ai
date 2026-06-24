from Bio.Seq import Seq


def analyze_dna(sequence: str):

    sequence = sequence.upper()

    gc_count = sequence.count("G") + sequence.count("C")

    gc_content = (gc_count / len(sequence)) * 100

    protein = str(Seq(sequence).translate())

    return {
        "gc_content": round(gc_content, 2),
        "protein": protein
    }