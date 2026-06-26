
import { useState } from "react";
import axios from "axios";

function DNAAnalyzer() {
  const [sequence, setSequence] = useState("");
  const [result, setResult] = useState(null);

  const analyzeDNA = async () => {
    try {
      const response = await axios.post(
        "https://healthassist-ai-p46y.onrender.com/analyze-sequence",
        null,
        {
          params: {
            sequence: sequence,
          },
        }
      );

      setResult(response.data);
    } catch (error) {
      console.error(error);
      alert("Error analyzing DNA sequence");
    }
  };

  return (
    <div>
      <h2>🧬 DNA Analyzer</h2>

      <input
        type="text"
        placeholder="Enter DNA sequence"
        value={sequence}
        onChange={(e) => setSequence(e.target.value)}
      />

      <button onClick={analyzeDNA}>
        Analyze
      </button>

      {result && (
        <div>
          <h3>Results</h3>

          <p>GC Content: {result.gc_content}%</p>

          <p>Protein: {result.protein}</p>
        </div>
      )}
    </div>
  );
}

export default DNAAnalyzer;
