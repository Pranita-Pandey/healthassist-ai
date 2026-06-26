
import { useState } from "react";
import axios from "axios";

function ImageUploader() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);

  const uploadImage = async () => {
    if (!file) {
      alert("Please select an image first.");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await axios.post(
        "https://healthassist-ai-p46y.onrender.com/upload-image",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
        }
      );

      setResult(response.data);
    } catch (error) {
      console.error("Upload Error:", error);
      alert("Error uploading image");
    }
  };

  return (
    <div>
      <h2>📷 Medical Image Analysis</h2>

      <input
        type="file"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <br />
      <br />

      <button onClick={uploadImage}>
        Upload Image
      </button>

      {result && (
        <div>
          <h3>Prediction Results</h3>

          <p>
            Prediction: {result.prediction}
          </p>

          <p>
            Confidence: {result.confidence}
          </p>
        </div>
      )}
    </div>
  );
}

export default ImageUploader;
