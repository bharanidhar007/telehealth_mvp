
import React from 'react';
export default function Video(){
  return <div style={{padding:20,fontFamily:'Arial'}}>
    <h2>Video Consult (Placeholder)</h2>
    <p>This is a placeholder. Replace with Jitsi/Agora/Twilio embed or WebRTC implementation.</p>
    <iframe src="https://meet.jit.si" style={{width:'100%', height:'80vh', border:0}} title="video"></iframe>
  </div>
}
