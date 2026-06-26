import { useState } from "react";
import axios from "axios";

function Chatbot() {

  const [question, setQuestion] = useState("");
  const [response, setResponse] = useState("");

  const askChatbot = async () => {

    try {

      const result = await axios.post(
    "https://healthassist-ai-p46y.onrender.com/chat",
    null,
        {
          params: {
            question: question
          }
        }
      );

      setResponse(result.data.response);

    } catch (error) {

      setResponse("Error connecting to backend.");

    }

  };

  return (

    <div>

      <h2>🤖 Medical Chatbot</h2>

      <input
        type="text"
        placeholder="Ask a medical question..."
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
      />

      <button onClick={askChatbot}>
        Ask
      </button>

      <h3>Response:</h3>

      <p>{response}</p>

    </div>

  );

}

export default Chatbot;