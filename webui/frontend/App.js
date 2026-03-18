import React, { useState } from "react";

function App() {
  const [agentName, setAgentName] = useState("");
  const [response, setResponse] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    const res = await fetch("http://localhost:8000/create-agent", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name: agentName }),
    });
    const data = await res.json();
    setResponse(data);
  };

  return (
    <div style={{ padding: 32 }}>
      <h1>Agent Creation Tool</h1>
      <form onSubmit={handleSubmit}>
        <label>
          Agent Name:
          <input
            type="text"
            value={agentName}
            onChange={(e) => setAgentName(e.target.value)}
            required
          />
        </label>
        <button type="submit">Create Agent</button>
      </form>
      {response && (
        <div style={{ marginTop: 16 }}>
          <strong>Response:</strong>
          <pre>{JSON.stringify(response, null, 2)}</pre>
        </div>
      )}
    </div>
  );
}

export default App;
