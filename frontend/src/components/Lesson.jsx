import React from 'react'

export default function Lesson({lesson}){
  return (
    <div style={{border:'1px solid #ddd',padding:12,marginBottom:8,borderRadius:6}}>
      <h3>{lesson.title}</h3>
      <p><strong>Arabic:</strong> {lesson.arabic}</p>
      <p><strong>Transliteration:</strong> {lesson.transliteration}</p>
      <p><strong>Translation:</strong> {lesson.translation}</p>
    </div>
  )
}
