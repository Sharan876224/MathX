import markdown
from xhtml2pdf import pisa
import sys

def convert_md_to_pdf(md_file, pdf_file):
    print(f"Reading {md_file}...")
    with open(md_file, "r", encoding="utf-8") as f:
        md_text = f.read()

    print("Converting Markdown to HTML...")
    html_text = markdown.markdown(md_text, extensions=['tables', 'fenced_code'])
    
    html = f"""
    <html>
    <head>
    <style>
      @page {{ margin: 2cm; }}
      body {{ font-family: Helvetica, Arial, sans-serif; font-size: 14px; line-height: 1.6; color: #333; }}
      h1 {{ color: #2c3e50; border-bottom: 2px solid #eee; padding-bottom: 10px; font-size: 28px; }}
      h2 {{ color: #2980b9; margin-top: 25px; font-size: 22px; }}
      h3 {{ color: #8e44ad; font-size: 18px; }}
      hr {{ color: #eee; background-color: #eee; height: 1px; border: none; }}
      code {{ background-color: #f8f9fa; border: 1px solid #eaecf0; padding: 2px 5px; border-radius: 3px; font-family: Courier, monospace; font-size: 13px; }}
      pre {{ background-color: #f8f9fa; border: 1px solid #eaecf0; padding: 15px; border-radius: 5px; }}
      li {{ margin-bottom: 8px; }}
    </style>
    </head>
    <body>
    {html_text}
    </body>
    </html>
    """

    print(f"Compiling PDF out to {pdf_file}...")
    with open(pdf_file, "wb") as pdf_out:
        pisa_status = pisa.CreatePDF(html, dest=pdf_out)
        
    if pisa_status.err:
        print("Error generating PDF")
        sys.exit(1)
    else:
        print(f"Successfully generated {pdf_file}")

if __name__ == "__main__":
    convert_md_to_pdf("MathX_Documentation.md", "MathX_Documentation.pdf")
