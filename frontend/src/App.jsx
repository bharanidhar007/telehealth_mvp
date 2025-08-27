
import React, {useEffect, useState} from 'react';
function App(){
  const [doctors, setDoctors] = useState([]);
  useEffect(()=>{
    fetch('http://localhost:8000/api/doctors/')
      .then(r=>r.json())
      .then(setDoctors)
      .catch(()=>{});
  },[]);
  return (
    <div style={{fontFamily:'Arial', padding:20}}>
      <h1>Telehealth MVP</h1>
      <p>Simple demo frontend. Click a doctor to book a demo appointment (creates appointment for demo patient).</p>
      <ul>
        {doctors.map(d=>(
          <li key={d.id}>
            <strong>{d.user.first_name} {d.user.last_name}</strong> — {d.specialty}
            <div>{d.bio}</div>
            <button onClick={()=>{
              const payload = {doctor:{id:d.id}, datetime: new Date().toISOString(), notes:'Demo booking'};
              fetch('http://localhost:8000/api/appointments/', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(payload)})
              .then(r=>r.json()).then(()=>alert('Appointment created (demo)')).catch(()=>alert('Failed'));
            }}>Book Demo</button>
            <button onClick={()=>window.open('/video','_blank')}>Open Video (placeholder)</button>
          </li>
        ))}
      </ul>
      <hr/>
      <p>Video consults require integrating a provider (Jitsi/Agora/Twilio). The current link opens a placeholder page.</p>
    </div>
  )
}
export default App;
