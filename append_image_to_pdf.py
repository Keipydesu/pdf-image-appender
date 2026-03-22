import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
from pypdf import PdfWriter

def append_image_to_pdf():
    # Initialize and hide the main tkinter window
    root = tk.Tk()
    root.withdraw()
    
    # Prompt the user to select the PDF file
    pdf_path = filedialog.askopenfilename(
        title="Select the target PDF file",
        filetypes=[("PDF files", "*.pdf")]
    )
    if not pdf_path:
        print("No PDF file selected. Exiting.")
        return
        
    # Prompt the user to select the PNG file
    png_path = filedialog.askopenfilename(
        title="Select the PNG image to append",
        filetypes=[("PNG/Image files", "*.png;*.jpg;*.jpeg"), ("All files", "*.*")]
    )
    if not png_path:
        print("No image file selected. Exiting.")
        return
        
    # Prompt the user to select where to save the output PDF
    output_path = filedialog.asksaveasfilename(
        title="Save appended PDF as",
        defaultextension=".pdf",
        filetypes=[("PDF files", "*.pdf")]
    )
    if not output_path:
        print("No output file specified. Exiting.")
        return
        
    try:
        print(f"Opening original PDF: {pdf_path}")
        print(f"Opening image: {png_path}")
        
        # Open and convert Image to temporary PDF
        image = Image.open(png_path)
        
        # Convert image to RGB if it has an alpha channel or color palette
        if image.mode in ("RGBA", "P", "LA"):
            image = image.convert("RGB")
            
        temp_pdf_path = "temp_converted_image.pdf"
        
        # Save the image as a PDF
        image.save(temp_pdf_path, "PDF", resolution=100.0)
        
        # Prepare to merge PDFs
        merger = PdfWriter()
        
        # Append original PDF
        merger.append(pdf_path)
        
        # Append the new image PDF
        merger.append(temp_pdf_path)
        
        # Write merged file to the specified output path
        with open(output_path, "wb") as output_file:
            merger.write(output_file)
            
        merger.close()
        
        # Clean up temporary PDF file
        if os.path.exists(temp_pdf_path):
            os.remove(temp_pdf_path)
            
        success_msg = f"Successfully appended the image to the PDF!\nSaved to: {output_path}"
        print(success_msg)
        messagebox.showinfo("Success", success_msg)
        
    except Exception as e:
        error_msg = f"An error occurred:\n{str(e)}"
        print(error_msg)
        messagebox.showerror("Error", error_msg)
        
    finally:
        root.destroy()

if __name__ == "__main__":
    print("Starting PDF appender program...")
    append_image_to_pdf()
