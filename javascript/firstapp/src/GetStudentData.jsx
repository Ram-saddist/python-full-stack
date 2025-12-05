import React, { useState, useEffect } from 'react'
import axios from "axios"

export default function GetStudentData() {
    const [students,setStudents]=useState([])
    useEffect(()=>{
        getStudents()
    },[])

    async function getStudents(){
        await axios.get("http://127.0.0.1:5000/retrieve")
            .then((res)=>{
                console.log(res.data)
                setStudents(res.data)
            })
    }
    return (
        <div>
            <h2>Students data</h2>
            {
                students.map((i)=>(
                    <div key={i.id}>
                        <p>Name: {i.name}</p>    
                        <p>ID: {i.id}</p>
                        <p>City: {i.city}</p>
                    </div>
                ))
            }
        </div>
    )
}
