from pypdf import PdfReader, PdfWriter
from PIL import Image
from pathlib import Path
import io
import fitz
import zipfile

def merge_pdfs(files):
    writer = PdfWriter()

    for file in files:
        reader = PdfReader(file)

        for page in reader.pages:
            writer.add_page(page)

    output = io.BytesIO()
    writer.write(output)
    output.seek(0)

    return output


def split_pdf(file, page_selection):

    reader = PdfReader(file)

    total_pages = len(reader.pages)

    if total_pages == 0:
        raise ValueError("PDF contains no pages.")

    if not page_selection:
        raise ValueError("Please enter the pages you want to extract.")

    writer = PdfWriter()

    selected_pages = set()

    try:

        parts = page_selection.split(",")

        for part in parts:

            part = part.strip()

            if not part:
                raise ValueError("Invalid page selection.")

            if "-" in part:

                range_parts = part.split("-")

                if len(range_parts) != 2:
                    raise ValueError("Invalid page range.")

                start = int(range_parts[0].strip())
                end = int(range_parts[1].strip())

                if start > end:
                    raise ValueError("Start page cannot exceed end page.")

                pages = range(start, end + 1)

            else:

                pages = [int(part)]

            for page in pages:

                if page < 1 or page > total_pages:
                    raise ValueError(
                        f"Page {page} does not exist. "
                        f"This PDF has {total_pages} pages."
                    )

                selected_pages.add(page)

    except ValueError as error:

        if str(error).startswith("Page "):
            raise

        raise ValueError(
            "Invalid format. Use examples like 1-5 or 2,4,6."
        )

    for page_number in sorted(selected_pages):

        writer.add_page(reader.pages[page_number - 1])

    output = io.BytesIO()

    writer.write(output)

    output.seek(0)

    return output


def images_to_pdf(files):
    images = []

    for file in files:
        image = Image.open(file).convert("RGB")
        images.append(image.copy())

    if not images:
        raise ValueError("No valid images uploaded")

    output = io.BytesIO()

    images[0].save(
        output,
        format="PDF",
        save_all=True,
        append_images=images[1:]
    )

    output.seek(0)
    return output

def pdf_to_images(file):

    pdf_bytes = file.read()

    pdf_document = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    output = io.BytesIO()

    with zipfile.ZipFile(
        output,
        "w",
        zipfile.ZIP_DEFLATED
    ) as zip_file:

        for page_number, page in enumerate(pdf_document):

            pix = page.get_pixmap(
                matrix=fitz.Matrix(2, 2),
                alpha=False
            )

            image_bytes = pix.tobytes("png")

            zip_file.writestr(
                f"page_{page_number + 1}.png",
                image_bytes
            )

    pdf_document.close()

    output.seek(0)

    return output