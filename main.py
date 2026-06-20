from dna import DNASequence
from mutation import detect_mutations
from visualise import plot_gc_content, plot_codon_frequency
def main():
    print("DNA Sequence Analysis Toolkit")
    while True:
        print("1. GC Content")
        print("2. Reverse Complement")
        print("3. Codon Frequency")
        print("4. Mutation Detection")
        print("5. Protein Translation")
        print("6. GC Content Chart")
        print("7. Codon Frequency Chart")
        print("8. Exit")
        choice = input("Enter your option:")
        if choice == "8":
            print("Goodbye")
            break 
        elif choice == "1":
            seq = input("Enter Sequence:")
            dna = DNASequence(seq)
            print("GC Content:", dna.gc_content())
            print("AT Content:", round(100 - dna.gc_content(),2))
        elif choice == "2":
            seq = input("Enter Sequence:")
            dna = DNASequence(seq)
            print("Reverse Complement:", dna.reverse_complement())
        elif choice == "3":
            seq = input("Enter Sequence:")
            dna = DNASequence(seq)
            print("Codon Frequency:", dna.codon_frequency())
        elif choice == "4":
            seq1 = input("Enter first Sequence:")
            seq2 = input("Enter second Sequence:")
            print("Mutation Detection:", detect_mutations(seq1, seq2))
        elif choice == "5":
            seq = input("Enter Sequence:")
            dna = DNASequence(seq)
            print("Translation:", dna.translate())
        elif choice == "6":
            seq = input("Enter Sequence:")
            dna = DNASequence(seq)
            plot_gc_content(dna)
        elif choice == "7":
            seq = input("Enter Sequence:")
            dna = DNASequence(seq)
            plot_codon_frequency(dna)
        else:
            print("Invalid option, enter option 1-8")
main()