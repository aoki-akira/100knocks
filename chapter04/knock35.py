import spacy
from graphviz import Digraph

text = "メロスは激怒した。"

nlp = spacy.load("ja_ginza")
doc = nlp(text)

graph = Digraph(format="png")

graph.attr("node", fontname="Meiryo")
graph.attr("edge", fontname="Meiryo")

for token in doc:
    graph.node(str(token.i), token.text)

for token in doc:
    if token.head != token:
        graph.edge(str(token.i), str(token.head.i))

graph.render("out/knock35", view=True)