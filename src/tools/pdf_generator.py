import markdown
import os

def save_as_pdf(markdown_text, filename="final_resume"):
    # Convert MD to HTML
    html_text = markdown.markdown(markdown_text)
    
    # CSS Styling
    css_style = """
    <style>
        body { font-family: sans-serif; font-size: 11pt; line-height: 1.5; color: #333; max-width: 800px; margin: 0 auto; padding: 20px; }
        h1 { font-size: 24pt; color: #2c3e50; border-bottom: 2px solid #2c3e50; }
        h2 { font-size: 14pt; color: #16a085; margin-top: 25px; text-transform: uppercase; border-bottom: 1px solid #eee; }
        ul { margin-top: 5px; padding-left: 20px; }
        li { margin-bottom: 3px; }
    </style>
    """
    
    full_html = f"<html><head>{css_style}</head><body>{html_text}</body></html>"

    # Save as HTML first
    html_filename = f"{filename}.html"
    with open(html_filename, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Saved HTML version to: {html_filename}")

    # Try to save as PDF
    try:
        from weasyprint import HTML
        pdf_filename = f"{filename}.pdf"
        HTML(string=full_html).write_pdf(pdf_filename)
        print(f"SUCCESS: Saved PDF to {pdf_filename}")
    except Exception:
        print(f"NOTE: PDF generation failed (missing GTK). Use the HTML file instead.")