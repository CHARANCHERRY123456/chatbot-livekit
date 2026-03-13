import { useEffect, useState } from "react";
import { Room, RoomEvent } from "livekit-client";

const livekit_url = "wss://first-app-vt9pvf0h.livekit.cloud";
// const livekit_url = "ws://127.0.0.1:7880"/

export default function App(){
  const [room , setRoom] = useState(null);
  const [msg , setMsg] = useState("");
  const [messages , setMessages] = useState([]);


  useEffect(()=> {
    async function connect() {
      const res = await fetch("http://localhost:8000/get-token?username=user1");
      const {token} = await res.json();
      const r = new Room();

      await r.connect(livekit_url , token , {autoSubscribe: true});

      r.on(RoomEvent.DataReceived , (pay)=>{
        const text = new TextDecoder().decode(pay);
        setMessages((prev)=> [...prev , "Bot : " + text ])
      });

      setRoom(r);
    }


    connect();
  } , []);


  async function send() {
    if(!msg ||  !room) return;

    console.log("sending the message " , msg);
    
    setMessages((prev) => [...prev , "You : " + msg]);

    await room.localParticipant.publishData(
      new TextEncoder().encode(msg)
    );

    setMsg("");

  }


  return (
    <div style={{ padding: 40 }}>
      <h2>LiveKit Chat</h2>

      {messages.map((m, i) => (
        <div key={i}>{m}</div>
      ))}

      <input
        value={msg || ""}
        onChange={(e) => setMsg(e.target.value)}
        placeholder="Type message"
      />

      <button onClick={send}>Send</button>
    </div>
  );
}