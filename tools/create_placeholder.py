
import matplotlib.pyplot as plt

def create_placeholder(text, filename):
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.text(0.5, 0.5, text, 
            fontsize=20, ha='center', va='center', 
            bbox=dict(boxstyle="round", fc="white", ec="red"))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['bottom'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.set_facecolor('#F0F0F0')
    
    plt.savefig(filename, bbox_inches='tight', dpi=100)
    print(f"Created placeholder: {filename}")

if __name__ == "__main__":
    create_placeholder("Image Download Failed\nPlease Replace Manually\n(See images/ folder)", "examples/ppt169_苏大麦肯锡_数据可视化严谨版/images/placeholder.png")
