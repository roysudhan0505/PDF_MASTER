let selectedTool = "";

const fileInput = document.getElementById("fileInput");

function selectTool(tool) {

    selectedTool = tool;

    const titles = {
        "merge": "Merge PDF Files 📑",
        "split": "Split PDF Files ✂️",
        "pdf-to-images": "Convert PDF to Images 🖼️",
        "images-to-pdf": "Convert Images to PDF 📄"
    };

    const splitOptions = document.getElementById("split-options");

    splitOptions.hidden = tool !== "split";

    document.getElementById("pageSelection").value = "";

    document.getElementById("upload-title").innerText = titles[tool];

    document.getElementById("upload-description").innerText =
        "Select your files to continue.";

    document.getElementById("file-list").innerText = "";

    document.getElementById("status").innerText = "";

    fileInput.value = "";

    document.getElementById("process-button").hidden = true;

    document.getElementById("upload").scrollIntoView({
        behavior: "smooth"
    });
}


function uploadFiles() {

    if (!selectedTool) {
        alert("Please select a PDF tool first!");
        return;
    }

    fileInput.click();
}


fileInput.addEventListener("change", function () {

    const files = Array.from(fileInput.files);

    document.getElementById("file-list").innerText =
        files.length + " file(s) selected";

    document.getElementById("process-button").hidden =
        files.length === 0;

});


// IMAGE COMPRESSION FUNCTION
async function compressImage(file) {

    const image = await createImageBitmap(file);

    const MAX_DIMENSION = 2000;
    const MAX_FILE_SIZE = 1.5 * 1024 * 1024;

    // Keep small images unchanged
    if (
        file.size <= MAX_FILE_SIZE &&
        image.width <= MAX_DIMENSION &&
        image.height <= MAX_DIMENSION
    ) {
        image.close();
        return file;
    }

    // Calculate new dimensions
    const scale = Math.min(
        1,
        MAX_DIMENSION / image.width,
        MAX_DIMENSION / image.height
    );

    const width = Math.round(image.width * scale);
    const height = Math.round(image.height * scale);

    const canvas = document.createElement("canvas");

    canvas.width = width;
    canvas.height = height;

    const context = canvas.getContext("2d");

    context.drawImage(image, 0, 0, width, height);

    image.close();

    // Convert to compressed JPEG
    const compressedBlob = await new Promise((resolve, reject) => {

        canvas.toBlob(
            blob => {
                if (blob) {
                    resolve(blob);
                } else {
                    reject(new Error("Image compression failed."));
                }
            },
            "image/jpeg",
            0.82
        );

    });

    const filename = file.name.replace(/\.[^.]+$/, "") + ".jpg";

    return new File(
        [compressedBlob],
        filename,
        {
            type: "image/jpeg"
        }
    );
}


// MAIN PROCESSING FUNCTION
async function processFiles() {

    const files = Array.from(fileInput.files);

    if (files.length === 0) {
        alert("Please select files first!");
        return;
    }

    const processButton = document.getElementById("process-button");
    const status = document.getElementById("status");

    processButton.disabled = true;

    try {

        let processedFiles = files;

        // Compress images only for Images to PDF
        if (selectedTool === "images-to-pdf") {

            status.innerText = "Optimizing images...";

            processedFiles = await Promise.all(
                files.map(file => compressImage(file))
            );

        }

        const formData = new FormData();

        processedFiles.forEach(file => {
            formData.append("files", file);
        });

        formData.append("tool", selectedTool);

        if (selectedTool === "split") {

            const pages = document.getElementById("pageSelection").value.trim();

            if (!pages) {
                alert("Please enter the pages you want to extract.");
                return;
            }

            formData.append("pages", pages);

        }

        status.innerText = "Processing your files...";

        const response = await fetch("/api/process", {
            method: "POST",
            body: formData
        });

        if (!response.ok) {

            const errorText = await response.text();

            let errorMessage;

            try {
                const errorData = JSON.parse(errorText);
                errorMessage = errorData.error || errorData.message;
            } catch {
                errorMessage = errorText;
            }

            throw new Error(
                errorMessage || `Server error (${response.status})`
            );

        }

        const blob = await response.blob();

        const url = URL.createObjectURL(blob);

        const link = document.createElement("a");

        link.href = url;

        if (selectedTool === "pdf-to-images") {
            link.download = "PDF_MASTER_Images.zip";
        } else {
            link.download = "PDF_MASTER_output.pdf";
        }

        document.body.appendChild(link);

        link.click();

        link.remove();

        setTimeout(() => URL.revokeObjectURL(url), 1000);

        status.innerText =
            "Your file is ready for download!";

    } catch (error) {

        status.innerText = "Error: " + error.message;

    } finally {

        processButton.disabled = false;

    }

}