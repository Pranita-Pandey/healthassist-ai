import DashboardStats from "./components/DashboardStats";
import "./App.css";
import { useState } from "react";

import Navbar from "./Navbar";
import Footer from "./Footer";

import Chatbot from "./components/Chatbot";
import DNAAnalyzer from "./components/DNAAnalyzer";
import ImageUploader from "./components/ImageUploader";

function App() {

  const [darkMode, setDarkMode] = useState(false);

  return (

    <div className={darkMode ? "container dark" : "container"}>

      <Navbar />

      <DashboardStats />
      <button
        onClick={() => setDarkMode(!darkMode)}
        style={{ marginBottom: "20px" }}
      >
        {darkMode ? "☀️ Light Mode" : "🌙 Dark Mode"}
      </button>

      <div className="card">
        <Chatbot />
      </div>

      <div className="card">
        <DNAAnalyzer />
      </div>

      <div className="card">
        <ImageUploader />
      </div>

      <Footer />

    </div>

  );

}

export default App;