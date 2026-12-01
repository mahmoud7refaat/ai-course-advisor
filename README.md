# AI Course Advisor

A desktop chat app (Tkinter) that acts as a simple academic advisor. Ask about available courses, prices and instructors, or calculate a discount.

![Screenshot](docs/screenshot.jpg)

## Features

- Searches a local course file (`courses_data.txt`) with simple keyword retrieval
- Calculates discounts, for example: "Apply 20 percent discount on 6000"
- Optional LLM answers through the OpenRouter API
- Works without an API key: it then answers with the matching lines from the local course file
- Understands English and some Arabic keywords

## Tech stack

Python, Tkinter, `requests`, OpenRouter API (optional)

## Getting started

```bash
git clone https://github.com/mahmoud7refaat/ai-course-advisor.git
cd ai-course-advisor
pip install -r requirements.txt
python app.py
```

Tkinter ships with most Python installs. To turn on LLM answers, set your own OpenRouter key before running:

```bash
# Windows (cmd)
set OPENROUTER_API_KEY=your_key
# macOS / Linux
export OPENROUTER_API_KEY=your_key
```

Never commit an API key to the repository.

## Data format

`courses_data.txt` has one course per line:

```
Name | Category: ... | Price: ...$ | Discount: ...% | Instructor: ...
```

The courses and instructors in this file are sample data for demonstration.

## Author

Mahmoud Refaat, AI student at Assiut National University

## License

MIT
