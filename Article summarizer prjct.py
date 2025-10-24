from tkinter import *
from tkinter import ttk
from newspaper import Article
from googletrans import Translator
import nltk
nltk.download('punkt')

def clear_previous_output():
    """Clears all widgets inside the frame except the initial input and buttons."""
    for widget in frame.winfo_children():
        if not isinstance(widget, (Entry, Label, Button, Radiobutton)):
            widget.pack_forget()


def translate_news():
    clear_previous_output()  # Clear previous results
    
    # Get the article from the provided URL
    article = Article(news_url.get())
    article.download()
    article.parse()
    article.nlp()
    
    # Initialize the translator
    translator = Translator()
    art_title = translator.translate(article.title, dest=btn2.get())
    article_sum = translator.translate(article.summary, dest=btn2.get())
    art_content = translator.translate(article.text, dest=btn2.get())
    
    # Printing title
    title_label = Label(frame, text="Article Title:", font=art_label, bg="#F4F4F9")
    title_label.pack(pady=5, anchor="w", padx=20)

    article_title = Text(frame, height=2, width=65, wrap="word", font=art_cont, borderwidth=2, bg="#F1F1F1")
    article_title.insert("end", art_title.text)
    article_title.config(state="disabled")
    article_title.pack(pady=3, padx=20, fill=X)

    # Printing summary
    summary_label = Label(frame, text="Article Summary:", font=art_label, bg="#F4F4F9")
    summary_label.pack(pady=5, anchor="w", padx=20)

    text_box = Text(frame, height=5, width=65, wrap="word", font=art_cont, borderwidth=2, bg="#F1F1F1")
    text_box.insert("end", article_sum.text)
    text_box.config(state="disabled")
    text_box.pack(fill=BOTH, expand=True, padx=20, pady=3)

    # Printing publisher date
    publish_label = Label(frame, text="Article Publish Date:", font=art_label, bg="#F4F4F9")
    publish_label.pack(pady=5, anchor="w", padx=20)

    article_publish = Text(frame, height=1, width=50, font=art_cont, borderwidth=2, bg="#F1F1F1")
    if article.publish_date:
        article_publish.insert("end", article.publish_date.strftime('%Y-%m-%d'))
    else:
        article_publish.insert("end", "Publish date not available")
    article_publish.config(state="disabled")
    article_publish.pack(pady=3, padx=20)

    # Printing Image top link
    link_label = Label(frame, text="Article Image link:", font=art_label, bg="#F4F4F9")
    link_label.pack(pady=5, anchor="w", padx=20)

    label_image = Text(frame, font=art_cont, height=2, width=65, borderwidth=2, bg="#F1F1F1")
    label_image.insert("end", article.top_image)
    label_image.config(state="disabled")
    label_image.pack(pady=10, padx=20)

# GUI Design
root = Tk()
root.title("News Translator & Summarizer")
root.geometry("600x700")
root.configure(bg="#F4F4F9")  # Changed background color to #F4F4F9

# Canvas for scrollable area
canvas = Canvas(root, bg="#F4F4F9")  # Set canvas background to match the root
canvas.pack(side=LEFT, fill=BOTH, expand=True)

# Scrollbar attached to the canvas
scrollbar = Scrollbar(root, orient=VERTICAL, command=canvas.yview)
scrollbar.pack(side=RIGHT, fill=Y)

canvas.configure(yscrollcommand=scrollbar.set)

frame = Frame(canvas, bg="#F4F4F9")  # Set frame background to match the root
canvas.create_window((0, 0), window=frame, anchor=NW)

# Update the scrolling region when the window size changes
frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

# Fonts for labels and content
art_label = ("calibri", 14, "bold")
art_cont = ("calibri", 12)

# Url Entry field
Label(frame, text="Enter URL", font=('arial', 18, 'bold'), bg="#F4F4F9").pack(pady=10)
news_url = Entry(frame, width=65, borderwidth=2, font=("verdana", 11))
news_url.configure(highlightbackground="blue", highlightcolor="blue")
news_url.pack(pady=10, padx=20)

# Language selection with box frame around the radio buttons
language_frame = Frame(frame, bg="#F4F4F9", bd=2, relief=SOLID)  # Box frame for language selection
language_frame.pack(pady=10, padx=20, fill=X)

my_label = Label(language_frame, text="Select Language for Translation", font=art_label, bg="#F4F4F9")
my_label.pack(pady=10)

# Radio button for language selection
font_radio = ("calibri", 13)
btn2 = StringVar(value="en")
Radiobutton(language_frame, text="English", value="en", variable=btn2, font=font_radio, bg="#F4F4F9", selectcolor="#ADD8E6").pack(pady=5)
Radiobutton(language_frame, text="Hindi", value="hi", variable=btn2, font=font_radio, bg="#F4F4F9", selectcolor="#ADD8E6").pack(pady=5)
Radiobutton(language_frame, text="Kannada", value="kn", variable=btn2, font=font_radio, bg="#F4F4F9", selectcolor="#ADD8E6").pack(pady=5)

# Translation and summarization button
translate_button = Button(frame, text="Translate and Summarize", font=("verdana", 11, "bold"), bg="#4CAF50", fg="white", relief=SOLID, command=translate_news)
translate_button.pack(pady=15, padx=20)

root.mainloop()