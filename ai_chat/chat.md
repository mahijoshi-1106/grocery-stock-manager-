# AI Chat Summary: Smart Grocery Stock Manager

*This document summarizes the AI-assisted conversations during the development of the project.*

## 1. Project Problem and Research

### You

Help me identify a simple real-world problem at a local grocery shop and suggest a small project that can solve it.

### ChatGPT

Suggested building a simple grocery stock management tool to help a shopkeeper track daily stock, quantity sold, and remaining stock. The application can highlight products that have very little stock remaining.

---

## 2. Research on Existing Solutions

### You

Provide two existing solutions for this problem and explain why they may not fit a local grocery shop in simple terms.

### ChatGPT

Suggested two existing approaches:

1. **Manual Stock Checking:** The shopkeeper checks shelves manually to identify products that are running low. This can take time when there are many products.
2. **Inventory Management Software:** Software such as Square for Retail helps businesses manage products and monitor stock. However, a complete inventory system may require additional setup and regular data entry.

A simpler CSV-based application could be an easier starting point for a small grocery shop.

---

## 3. Writing Research Notes

### You

Help me write `research.md` with the problem in five lines, existing solutions, sources, and project idea in simple English.

### ChatGPT

Helped organize the research into these sections:

- Problem in five lines
- Existing Solution 1: Checking Shelves Manually
- Existing Solution 2: Inventory Management Software
- Sources
- Project Idea
- Limitations

---

## 4. Project Planning and Development

### You

Help me create a simple grocery stock management application using Python.

### ChatGPT

Suggested using Python and Streamlit to create a simple application that reads grocery stock records from a CSV file.

The planned features included:

- Displaying grocery stock records.
- Showing opening stock, quantity sold, and closing stock.
- Highlighting products with 5 or fewer units remaining.
- Showing the total quantity sold.
- Allowing the user to download the stock records.

---

## 5. Error Fixing – Requirements File

### You

I got an invalid requirement error while running `pip install -r requirements.txt`.

### ChatGPT

Identified that the requirements file contained literal `\n` characters instead of actual line breaks.

Suggested correcting it using:

```bash
printf 'streamlit>=1.35\npandas>=2.0\npytest>=8.0\n' > requirements.txt
```

Then installing the dependencies again:

```bash
pip install -r requirements.txt
```

---

## 6. Running the Application

### You

How do I run this project on my Mac?

### ChatGPT

Provided the following commands to create and activate a virtual environment, install dependencies, and start the application:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app/main.py
```

Also explained how to open the application in a browser using the local URL.

---

## 7. Understanding CSV Input

### You

Why do I have to upload a CSV file?

### ChatGPT

Explained that the application already reads the default CSV file included in the project. Uploading another CSV is optional and is useful when the shopkeeper wants to use updated stock records.

---

## Purpose of Using AI

I used ChatGPT for help with research organization, understanding the project approach, planning application features, setting up the Python environment, and fixing installation errors.

The shop visit, interaction with the shopkeeper, collection of real-world observations and data, and personal reflection were completed independently.