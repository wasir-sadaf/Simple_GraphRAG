from src.pipeline import build_graph, query_rag

if __name__ == "__main__":
    build_graph()

    print("Chat started. Type 'exit' to quit.\n")

    while True:
        q = input("Ask: ")

        if q.strip().lower() == "exit":
            print("Exiting... bye 👋")
            break

        print("\nAnswer:\n", query_rag(q))
        print("\n---\n")