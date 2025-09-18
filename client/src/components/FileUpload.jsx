// 1) imports
import { useState } from "react";

export default function PdfUploader() {
  const [uploadStatus, setUploadStatus] = useState("");

  // 🔹 File upload function
  const handleFileUpload = async (file) => {
    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch("http://127.0.0.1:8000/upload", {
        method: "POST",
        body: formData,
      });

      if (response.ok) {
        setUploadStatus("✅ File uploaded successfully!");
      } else {
        setUploadStatus("❌ Upload failed.");
      }
    } catch (error) {
      console.error("Error uploading file:", error);
      setUploadStatus("⚠️ Server error.");
    }
  };

  return (
    <div className="p-4 border rounded bg-gray-50">
      <h2 className="font-bold mb-2">Upload Research PDF</h2>
      <input
        type="file"
        accept="application/pdf"
        onChange={(e) => handleFileUpload(e.target.files[0])}
        className="mb-2"
      />
      <p>{uploadStatus}</p>
    </div>
  );
}
