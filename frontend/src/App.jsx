import { useState } from "react";

function App() {
  const [topic, setTopic] = useState("");
  const [response, setResponse] = useState("");

  const sendMessage = async () => {
    const res = await fetch("http://localhost:8000/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ prompt: topic }),
    });

    const data = await res.json();
    setResponse(data.response);
  };

  return (
    <div style={{ padding: 20 }}>
      <h1>JokeBot</h1>

      <label> Choose joke topic {'-> '}

        <select value={topic} onChange={(e) => setTopic(e.target.value)}>
          <option value="dad">Dad joke</option>
          <option value="chicken">Why chicken cross the road</option>
          <option value="dark">Dark humor</option>
        </select>

        <button onClick={sendMessage}>
          Generate
        </button>

      </label>

      <p>
        {response}
      </p>
    </div>
  );
}

export default App;