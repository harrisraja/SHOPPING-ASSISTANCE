# AI Shopping Assistant

This is an AI shopping assistant I made using LangGraph, Groq and Tavily web search, with a Streamlit page for the interface. You type what you want to buy and your budget, and it searches the web, compares the products it finds and recommends the one that fits best.

I made this project to learn how to build an AI agent with LangGraph that uses live web search.

## Try it

Live demo: https://shopping-assistant-production-1277317d.up.railway.app/

## Screenshot

![AI Shopping Assistant](<img width="2556" height="1055" alt="image" src="https://github.com/user-attachments/assets/6e1c4915-40c9-4d0d-ba8f-ba32253d5734" />
)

## What it can do

- Understand a normal sentence like "best laptops under Rs.60,000 for programming"
- Turn it into a proper web search query (product type, budget, features)
- Search the web for products, prices and specifications (focused on India)
- Compare the products and show the price, specifications, advantages, disadvantages and source link for each
- Suggest which product matches your needs best
- Show the raw search results in a section you can open, so you can check the sources yourself

The prompts tell the AI not to invent prices or specifications, to stay inside your budget and to say when some information is not available.

## How it works

The app is a LangGraph workflow with three steps:

```text
your question -> analyze -> search -> recommend -> answer
```

1. **analyze**: the Groq model converts your question into a search query
2. **search**: Tavily searches the web and returns the top 5 results
3. **recommend**: the model reads the results and writes the comparison and recommendation

## Tech used

- Python
- LangGraph and LangChain
- Groq (LLM)
- Tavily (web search)
- Streamlit (web interface)

## How to run it

You need Python installed and API keys from [Groq](https://console.groq.com) and [Tavily](https://tavily.com).

```bash
git clone https://github.com/harrisraja/SHOPPING-ASSISTANCE.git
cd SHOPPING-ASSISTANCE
pip install -r requirements.txt
```

Create a file named `.env` in the project folder and add your keys:

```env
GROQ_API_KEY=your_groq_key
TAVILY_API_KEY=your_tavily_key
```

Then start the app:

```bash
streamlit run app.py
```

It opens in your browser at http://localhost:8501.

## Folder structure

```text
app.py            - Streamlit page
agent.py          - LangGraph workflow (analyze, search, recommend)
prompts.py        - system prompt for the assistant
tools.py          - search, review and price tools
requirements.txt  - packages to install
```

## Things I want to add later

- Use the review and price comparison tools inside the workflow
- Let the user choose the country instead of only India
- Remember the conversation so I can ask follow-up questions
- Save my favourite products

## Made by

Harris Raja - [GitHub](https://github.com/harrisraja)
