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

async function processFiles() {

    const files = Array.from(fileInput.files);

    if (files.length === 0) {
        alert("Please select files first!");
        return;
    }

    const formData = new FormData();

    files.forEach(file => {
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

    document.getElementById("status").innerText =
        "Processing your files...";

    try {

        const response = await fetch("http://127.0.0.1:5000/api/process", {
            method: "POST",
            body: formData
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || "Processing failed");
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

        URL.revokeObjectURL(url);

        document.getElementById("status").innerText =
            "Your file is ready for download!";

    } catch (error) {

        document.getElementById("status").innerText =
            "Error: " + error.message;

    }

}