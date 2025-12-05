import React from 'react'
import GetStudentData from './GetStudentData.jsx'
import SendStudentData from './SendStudentData.jsx'

export default function App() {
  return (
    <div>
      <SendStudentData/>
      <GetStudentData/>
    </div>
  )
}