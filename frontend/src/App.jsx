import React, {useState} from "react";

export default function App(){
  const [messages, setMessages] = useState([
    {role: "system", content: "You are a helpful assistant."}
  ]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  async function send(){
    if(!input.trim()) return;
    const userMsg = {role: "user", content: input};
    const newMsgs = [...messages, userMsg];

    setMessages(newMsgs);
    setInput("");
    setLoading(true);
    try{
      const resp = await fetch("/api/chat", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({messages: newMsgs})
      });
      const data = await resp.json();
      if(data.reply){
        setMessages(prev => [...prev, {role:"assistant", content: data.reply}]);
      } else {
        setMessages(prev => [...prev, {role:"assistant", content: "Error: " + (data.error || "no reply")}]);
      }
    } catch(e){
      setMessages(prev => [...prev, {role:"assistant", content: "Network error: " + String(e)}]);
    } finally { setLoading(false); }
  }

  return (
    <div className="min-h-screen bg-slate-50 p-6">
      <div className="max-w-3xl mx-auto bg-white shadow p-4 rounded-lg">
        <h1 className="text-xl font-semibold mb-4">AI Agent (Llama 4 Maverick)</h1>
        <div className="space-y-3 mb-4">
          {messages.filter(m => m.role !== "system").map((m, i) => (
            <div key={i} className={`p-3 rounded ${m.role==="user" ? "bg-blue-50 self-end" : "bg-gray-100"}`}>
              <div className="text-sm">{m.content}</div>
            </div>
          ))}
        </div>

        <div className="flex gap-2">
          <input className="flex-1 border rounded p-2" value={input} onChange={e=>setInput(e.target.value)} placeholder="Ask something..." />
          <button onClick={send} disabled={loading} className="px-4 py-2 bg-blue-600 text-white rounded">
            {loading ? "..." : "Send"}
          </button>
        </div>
      </div>
    </div>
  );
}
