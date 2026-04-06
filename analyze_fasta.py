import matplotlib.pyplot as plt

file_path = "Arabidopsis_thaliana.TAIR10.dna.chromosome.1.fa"

sequence_length = 0
g_count = 0
c_count = 0

with open(file_path, "r") as file:
    for line in file:
        if line.startswith(">"):
            continue
        
        line = line.strip().upper()
        
        sequence_length += len(line)
        g_count += line.count("G")
        c_count += line.count("C")

gc_content = (g_count + c_count) / sequence_length * 100

print(f"Sequence Length: {sequence_length}")
print(f"GC Content: {gc_content:.2f}%")

labels = ["GC Content", "AT Content"]
values = [gc_content, 100 - gc_content]

plt.bar(labels, values)
plt.title("GC Content Visualization")
plt.ylabel("Percentage (%)")

plt.savefig("gc_content_plot.png")
plt.show()