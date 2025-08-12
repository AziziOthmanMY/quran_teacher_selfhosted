import React, {useEffect, useState} from 'react'
import Lesson from './components/Lesson'

export default function App(){
  const [lessons, setLessons] = useState([])
  useEffect(()=>{
    fetch('http://localhost:8000/lessons').then(r=>r.json()).then(setLessons).catch(()=>{})
  },[])
  return (
    <div style={{padding:20,fontFamily:'sans-serif'}}>
      <h1>Quran Teacher — Demo (Self-hosted)</h1>
      <p>Simple demo. Add your audio and try the score endpoint via the backend.</p>
      <div>
        {lessons.length===0 && <p>No lessons found in data/lessons.json — add sample data or edit <code>data/lessons.json</code>.</p>}
        {lessons.map((l,i)=>(<Lesson key={i} lesson={l} />))}
      </div>
    </div>
  )
}
