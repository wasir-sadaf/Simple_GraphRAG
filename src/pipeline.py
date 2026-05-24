from src.ingest import load_docs
from src.chunk import chunk_text
from src.embed import embed_text
from src.graph import add_chunk_node, add_edge, save_graph, G
from src.retrieve import vector_search, graph_expand
from src.llm import generate_answer

def build_graph():
    text = load_docs()
    chunks = chunk_text(text)

    embeddings = embed_text(chunks)

    prev_node = None

    for i, (chunk, emb) in enumerate(zip(chunks, embeddings)):
        node_id = f"chunk_{i}"
        add_chunk_node(node_id, chunk, emb)

        if prev_node:
            add_edge(prev_node, node_id)

        prev_node = node_id

    save_graph()


def query_rag(question):
    top_nodes = vector_search(question)
    expanded_nodes = graph_expand(top_nodes)

    context = "\n".join([
        G.nodes[n]["text"] for n, _ in expanded_nodes
    ])

    return generate_answer(context, question)