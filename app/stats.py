import matplotlib.pyplot as plt
import json

def show_graph():
    with open("app/rag/feedback.json", "r") as f:
        data = json.load(f)

    if len(data) == 0:
        print("No data to plot.")
        return

    ratings = [d["rating"] for d in data]

    x = list(range(1, len(ratings) + 1))  # query numbers

    plt.plot(x, ratings, marker='o')

    # 🔥 ADD THIS HERE
    avg = sum(ratings) / len(ratings)
    plt.axhline(y=avg, linestyle='--', label=f"Average ({avg:.2f})")

    plt.xlabel("Query Number")
    plt.ylabel("Rating")
    plt.title("RAG Performance Over Time")

    plt.ylim(0, 100)

    plt.grid()

    plt.legend()  # 🔥 taaki "Average line" dikhe

    plt.show()