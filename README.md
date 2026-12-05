# AI Blog Generator | LangChain & Streamlit

An AI-powered blog generator built using **Python, LangChain, Ollama, and Streamlit**. It uses a two-stage LLM workflow to plan and generate structured, SEO-friendly blog content based on a user's topic and preferred writing tone.

## Features

- **AI Blog Planning:** An LLM analyzes the given topic and creates a content brief.
- **Target Audience Analysis:** Identifies the intended readers and search intent.
- **SEO-Friendly Structure:** Generates relevant keywords and a logical H2/H3 outline.
- **AI Blog Drafting:** Converts the generated brief into a complete blog.
- **Custom Writing Tone:** Choose a preferred tone for your blog.
- **Local LLM Integration:** Uses Ollama to run language models locally.
- **Streamlit Interface:** Simple and interactive web-based UI.
- **Markdown Output:** Displays the generated blog in Markdown format.

## How It Works

The application follows a two-stage generation pipeline using LangChain.

### Stage 1: Blog Planning

The first LLM call acts as a professional blog strategist.

It generates:
- Search intent
- Target audience
- Relevant keywords
- Key subtopics
- Logical H2/H3 outline

### Stage 2: Blog Drafting

The second LLM call acts as a professional blog writer.

It takes the generated content brief and produces:
- Engaging introduction
- Structured blog sections
- Detailed explanations
- Relevant examples
- Meaningful conclusion

### Workflow

```text
User Input
    |
    v
Topic + Writing Tone
    |
    v
Blog Planning Chain
    |
    v
Content Brief
    |
    v
Blog Drafting Chain
    |
    v
Complete SEO-Friendly Blog
    |
    v
Streamlit UI
```

## Tech Stack

- **Python** – Core programming language
- **LangChain** – LLM orchestration and prompt management
- **Ollama** – Local LLM execution
- **Streamlit** – Web application interface
- **python-dotenv** – Environment variable management

## Project Structure

```text
AI-Blog-Generator/
│
├── app.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd AI-Blog-Generator
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download and install Ollama from:

https://ollama.com/

Pull your preferred model:

```bash
ollama pull qwen3:4b
```

You can use another model supported by Ollama as well.

### 5. Configure Environment Variables

Create a `.env` file in the root directory:

```env
model=qwen3:4b
```

Replace the model name with the Ollama model you want to use.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Usage

1. Enter your blog topic.
2. Select your preferred writing tone.
3. Click **Generate Blog**.
4. Wait for the AI to prepare the content brief.
5. The second stage generates the complete blog.
6. View the generated blog and its Markdown source.

## Learning Outcomes

This project demonstrates practical implementation of:

- LangChain ChatPromptTemplate
- ChatOllama integration
- StrOutputParser
- LCEL (LangChain Expression Language)
- Sequential LLM workflows
- Prompt engineering
- Multi-stage LLM applications
- Streamlit UI development
- Environment variable management

## Future Improvements

- Add blog length and target audience controls.
- Support multiple writing styles.
- Add Markdown and PDF export functionality.
- Implement streaming responses.
- Add an option to regenerate individual blog sections.
- Integrate web search for better factual accuracy and research.

## License

This project is open-source and available for learning and personal use.