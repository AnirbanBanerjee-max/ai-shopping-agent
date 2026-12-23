# 🛒 AI Shopping Agent

A chat app where you can search grocery products in plain English and place a **demo** order.

> **Note:** All products, reviews, and orders are **demo data** stored locally in SQLite. No real purchase or payment ever happens.

## What the app does
- Search ~50 grocery products across honey, coffee, snacks, cooking oil, and milk alternatives using natural language (e.g. *"find me organic honey under $20 with 4.5+ rating"*).
- Read customer reviews for products.
- Place a **demo order** (e.g. *"order the first one"*) and confirm or cancel it in the UI.

## Architecture

```mermaid
flowchart TD
    U["User (mobile / desktop)"] --> UI["Streamlit UI: app.py"]
    UI --> A["Agent loop: agent.py"]
    A <--> LLM["Gemini API"]
    A --> T["Tools: tools.py"]
    T --> DB[("SQLite: shop.db")]
    UI -- "Confirm button" --> O["confirm_order()"]
    O --> DB
```

## How to run

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Get a Gemini API key:**
   - Go to [Google AI Studio](https://aistudio.google.com/).
   - Sign in and click **Get API key** -> **Create API key**.
   - Copy `.env.example` to `.env` and paste your key:
     ```env
     GEMINI_API_KEY=your_api_key_here
     GEMINI_MODEL=gemini-3.1-flash-lite
     ```

3. **Seed the database:**
   ```bash
   python seed.py
   ```

4. **Run the app:**
   ```bash
   streamlit run app.py
   ```

5. **Run tests:**
   ```bash
   pytest
   ```
