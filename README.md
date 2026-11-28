<h1 align="center">🧠 NLP Playground</h1>

<p align="center">
Try seven NLP tasks in one simple web app. Type a text, pick a task, get the result.
</p>

<p align="center">
  <a href="https://nlpplayground-2re4ybpoptn8ekngzylxem.streamlit.app"><img src="https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit demo"></a>
  <a href="https://huggingface.co/spaces/Abdallah-Eldewany/NLP-playground"><img src="https://img.shields.io/badge/Live%20Demo-Hugging%20Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Hugging Face demo"></a>
</p>

## 🔗 Live demos

| Version | Link |
|---|---|
| Streamlit | https://nlpplayground-2re4ybpoptn8ekngzylxem.streamlit.app |
| Gradio (Hugging Face Spaces) | https://huggingface.co/spaces/Abdallah-Eldewany/NLP-playground |

> Both apps run on free hosting. If an app has been idle it may take a moment to wake up, and the first request can be slow while the models load.

## ✨ What it can do

| Task | What it does | Model |
|---|---|---|
| Sentiment | Tells if a text is positive or negative, with a confidence score | distilbert-base-uncased-finetuned-sst-2-english |
| Summarize | Shortens a long text into a few sentences | facebook/bart-large-cnn |
| NER | Finds names of people, places and organizations | dbmdz/bert-large-cased-finetuned-conll03-english |
| Question Answering | Answers a question using a paragraph you provide | deepset/roberta-base-squad2 |
| Text Generation | Continues the text you start writing | gpt2 |
| Translation | Translates English text to Arabic | Helsinki-NLP/opus-mt-en-ar |
| Zero-Shot | Classifies text into labels you choose, with no training | facebook/bart-large-mnli |

## 🚀 How to use it

1. Choose a task.
2. Write your text. For Question Answering, also write your question. For Zero-Shot, also write your labels separated by commas (for example: sports, politics, tech).
3. Press **Submit** and read the result.

## 🔄 End-to-end project

This project covers the full path from idea to a live product:

1. **Explore:** try pre-trained NLP models for each task in a Google Colab notebook.
2. **Build:** turn the notebook code into a clean web app, first with Streamlit and then with Gradio.
3. **Package:** list the required libraries in `requirements.txt` and fix version conflicts so the app installs cleanly.
4. **Version control:** keep the code in a GitHub repository.
5. **Deploy:** publish the app online on Streamlit Community Cloud and Hugging Face Spaces, so anyone can use it with a link.
6. **Test:** check each task on the live app.

## ⚙️ How it works

Each task uses a pre-trained model from the Hugging Face Transformers library. The app loads the model for the task you choose and runs it on your text. The Streamlit version keeps models in memory after the first use, so later requests are faster.

## 🛠️ Built with

- Python
- Hugging Face Transformers and PyTorch
- Streamlit and Gradio
- Streamlit Community Cloud and Hugging Face Spaces for hosting

## 📁 Project files

- `app.py`: the Streamlit app
- `requirements.txt`: the libraries needed to run it

The Gradio version lives in the Hugging Face Space linked above.

## 💻 Run it yourself

```
pip install -r requirements.txt
streamlit run app.py
```

## 👤 Author

Abdallah Eldewany
