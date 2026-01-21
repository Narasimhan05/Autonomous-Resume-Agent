import markdown
import os

def save_as_pdf(markdown_text, filename="final_resume"):
    # Convert MD to HTML with some CSS for styling
    html_text = markdown.markdown(markdown_text)
    
    # Professional Resume CSS
    css_style = """
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; font-size: 11pt; line-height: 1.5; color: #333; max-width: 800px; margin: 0 auto; padding: 20px; }
        h1 { font-size: 24pt; color: #2c3e50; border-bottom: 2px solid #2c3e50; margin-bottom: 10px; padding-bottom: 5px; }
        h2 { font-size: 14pt; color: #16a085; margin-top: 25px; text-transform: uppercase; letter-spacing: 1px; border-bottom: 1px solid #eee; }
        h3 { font-size: 12pt; font-weight: bold; margin-top: 15px; margin-bottom: 5px; }
        ul { margin-top: 5px; padding-left: 20px; }
        li { margin-bottom: 3px; }
        strong { color: #2980b9; }
    </style>
    """
    
    full_html = f"<html><head>{css_style}</head><body>{html_text}</body></html>"

    try:
        # Try to generate PDF (Requires GTK on Windows)
        from weasyprint import HTML
        pdf_filename = f"{filename}.pdf"
        HTML(string=full_html).write_pdf(pdf_filename)
        print(f"SUCCESS: Saved PDF to {pdf_filename}")
        
    except (ImportError, OSError):
        # Fallback to HTML if GTK is missing
        html_filename = f"{filename}.html"
        with open(html_filename, "w", encoding="utf-8") as f:
            f.write(full_html)
        print(f"WARNING: WeasyPrint (GTK) missing. Saved as HTML instead: {html_filename}")
        print("-> Open this HTML file in your browser and press Ctrl+P to save as PDF.")