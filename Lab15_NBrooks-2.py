"""
Nathan Brooks
4/30/2026
Plotting Cubic Numbers 
"""

import matplotlib.pyplot as plt

def first_five_cubes():
    """Creates a graph for the first five cubes."""
    input = [1, 2, 3, 4, 5]
    output = [1, 8, 27, 64, 125]

    fig, ax = plt.subplots()
    ax.plot(input, output)

    # Indicates the title as well as the x and y axis labels
    ax.set_title("First 5 Cubes", fontsize = 24)
    ax.set_xlabel("Value", fontsize = 14)
    ax.set_ylabel("Cube of Value", fontsize=14)

    # Sets how big the graph will be.   
    ax.axis([1, 5, 0, 130])

    plt.show()




first_five_cubes()

