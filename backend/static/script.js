let uploadedFileName = "";

function uploadAPK() {
    const fileInput = document.getElementById("apkFile");
    const status = document.getElementById("status");

    if (!fileInput || fileInput.files.length === 0) {
        status.innerText = "❌ Please select an APK file";
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    fetch("/upload-apk", {
        method: "POST",
        body: formData
    })
    .then(res => res.json())
    .then(data => {
        uploadedFileName = data.file_name;
        status.innerText = "✅ APK uploaded successfully";
    })
    .catch(err => {
        console.error(err);
        status.innerText = "❌ Upload failed";
    });
}

function scanAPK() {
    const status = document.getElementById("status");

    if (uploadedFileName === "") {
        status.innerText = "❌ Upload APK before scanning";
        return;
    }

    fetch("/scan-apk", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ file_name: uploadedFileName })
    })
    .then(() => {
        window.location.href = "/report-page";
    })
    .catch(err => {
        console.error(err);
        status.innerText = "❌ Scan failed";
    });
}

function downloadReport() {
    window.location.href = "/download-report";
}

if (window.location.pathname.includes("report-page")) {
    fetch("/report")
        .then(res => res.json())
        .then(data => {
            document.getElementById("report").innerText =
                JSON.stringify(data, null, 4);
            
            document.getElementById("highCount").innerText = data.summary.High;
            document.getElementById("mediumCount").innerText = data.summary.Medium;
            document.getElementById("lowCount").innerText = data.summary.Low;

            new Chart(document.getElementById("severityChart"), {
                type: "pie",
                data: {
                    labels: ["High", "Medium", "Low"],
                    datasets: [{
                        data: [
                            data.summary.High,
                            data.summary.Medium,
                            data.summary.Low
                        ]
                    }]
                }
            });
        });
}