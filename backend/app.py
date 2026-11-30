from firebase_database import (
    initialize_database,
    add_history,
    get_history
)

from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
from pathlib import Path


from pdf_operations import (
    merge_pdfs,
    split_pdf,
    images_to_pdf,
    pdf_to_images
)


app = Flask(__name__)
CORS(app)


# Initialize Firebase Firestore
initialize_database()


BASE_DIR = Path(__file__).resolve().parent

UPLOAD_FOLDER = BASE_DIR / "uploads"
OUTPUT_FOLDER = BASE_DIR / "outputs"

UPLOAD_FOLDER.mkdir(exist_ok=True)
OUTPUT_FOLDER.mkdir(exist_ok=True)


ALLOWED_PDF = {".pdf"}

ALLOWED_IMAGES = {
    ".png",
    ".jpg",
    ".jpeg",
    ".webp"
}


@app.route("/")
def home():

    return jsonify({
        "message": "PDF MASTER Backend is running!"
    })


@app.route("/api/process", methods=["POST"])
def process_pdf():

    try:

        tool = request.form.get("tool")

        files = request.files.getlist("files")

        if not files or not any(file.filename for file in files):

            return jsonify({
                "error": "Please upload files"
            }), 400


        output_mimetype = "application/pdf"


        # MERGE PDF
        if tool == "merge":

            if len(files) < 2:

                return jsonify({
                    "error": "Select at least two PDF files"
                }), 400


            for file in files:

                if Path(file.filename).suffix.lower() not in ALLOWED_PDF:

                    return jsonify({
                        "error": "Only PDF files are allowed"
                    }), 400


            result = merge_pdfs(files)

            filename = "merged.pdf"


        # SPLIT PDF
        elif tool == "split":

            if len(files) != 1:

                return jsonify({
                    "error": "Please upload exactly one PDF file."
                }), 400


            if Path(files[0].filename).suffix.lower() != ".pdf":

                return jsonify({
                    "error": "Please upload a PDF file."
                }), 400


            page_selection = request.form.get("pages", "")

            result = split_pdf(files[0], page_selection)

            filename = "PDF_MASTER_Split.pdf"


        # IMAGES TO PDF
        elif tool == "images-to-pdf":

            if any(
                Path(file.filename).suffix.lower() not in ALLOWED_IMAGES
                for file in files
            ):

                return jsonify({
                    "error": "Upload JPG, PNG or WEBP images only"
                }), 400


            result = images_to_pdf(files)

            filename = "images.pdf"


        # PDF TO IMAGES
        elif tool == "pdf-to-images":

            if len(files) != 1:

                return jsonify({
                    "error": "Please upload exactly one PDF"
                }), 400


            if Path(files[0].filename).suffix.lower() != ".pdf":

                return jsonify({
                    "error": "Please upload a PDF file"
                }), 400


            result = pdf_to_images(files[0])

            filename = "PDF_MASTER_Images.zip"

            output_mimetype = "application/zip"


        else:

            return jsonify({
                "error": "Invalid PDF operation"
            }), 400


        # Save operation details in Firebase Firestore

        uploaded_filenames = ", ".join(
            file.filename for file in files
        )


        add_history(
            operation=tool,
            filename=uploaded_filenames,
            status="Success"
        )


        # Return processed file

        return send_file(
            result,
            mimetype=output_mimetype,
            as_attachment=True,
            download_name=filename
        )


    except ValueError as error:

        return jsonify({
            "error": str(error)
        }), 400


    except Exception as error:

        app.logger.exception("PDF processing failed")

        return jsonify({
            "error": "Unable to process the uploaded files. Please check your files."
        }), 500



# PDF PROCESSING HISTORY API

@app.route("/api/history", methods=["GET"])
def history():

    try:

        records = get_history()

        return jsonify(records)

    except Exception:

        app.logger.exception("History retrieval failed")

        return jsonify({
            "error": "Unable to retrieve processing history"
        }), 500



if __name__ == "__main__":

    app.run(
        debug=True,
        port=5000
    )