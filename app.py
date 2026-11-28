import streamlit as st
from transformers import pipeline

st.title("NLP Playground")

TASKS = ["Sentiment", "Summarize", "NER", "Question Answering", "Text Generation", "Translation", "Zero-Shot"]
task = st.radio("Choose a task", TASKS, horizontal=True)


@st.cache_resource
def load(name, model, **kw):
    return pipeline(name, model=model, **kw)


text = st.text_area("Write the paragraph" if task == "Question Answering" else "Write your text")
question = st.text_input("Write your question") if task == "Question Answering" else ""
labels = st.text_input("Write labels separated by comma (e.g. sports, politics, tech)") if task == "Zero-Shot" else ""

if st.button("Submit", type="primary"):
    with st.spinner("Working..."):
        if task == "Sentiment":
            r = load("sentiment-analysis", "distilbert-base-uncased-finetuned-sst-2-english")(text)[0]
            st.write(f"{r['label']} ({r['score']:.0%})")
        elif task == "Summarize":
            r = load("summarization", "facebook/bart-large-cnn")(text, max_length=100, min_length=30, do_sample=False)
            st.write(r[0]["summary_text"])
        elif task == "NER":
            r = load("ner", "dbmdz/bert-large-cased-finetuned-conll03-english", aggregation_strategy="simple")(text)
            st.write("\n\n".join(f"{i['word']} -> {i['entity_group']} ({i['score']:.0%})" for i in r) or "No entities found")
        elif task == "Question Answering":
            st.write(load("question-answering", "deepset/roberta-base-squad2")(question=question, context=text)["answer"])
        elif task == "Text Generation":
            st.write(load("text-generation", "gpt2")(text, max_length=60, num_return_sequences=1)[0]["generated_text"])
        elif task == "Translation":
            st.write(load("translation_en_to_ar", "Helsinki-NLP/opus-mt-en-ar")(text, max_length=200)[0]["translation_text"])
        elif task == "Zero-Shot":
            r = load("zero-shot-classification", "facebook/bart-large-mnli")(text, [l.strip() for l in labels.split(",") if l.strip()])
            st.write("\n\n".join(f"{a} ({b:.0%})" for a, b in zip(r["labels"], r["scores"])))
