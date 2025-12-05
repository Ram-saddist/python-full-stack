import React, { useState } from 'react'
import axios from 'axios'
export default function SendStudentData() {
    const [formData,setFormData]=useState({
        id:"",
        name:"",
        city:""
    })
    function handleChange(e){
        //console.log(e.target.value)
        setFormData((prev)=>({
            ...prev,
            [e.target.name]: e.target.value
        }))
    }
    async function handleSubmit(e){
        console.log(formData)
        await axios.post("http://127.0.0.1:5000/create-student",formData)
            .then((res)=>{
                console.log(res)
            })
        setFormData({
            name:"", id:"", city:""
        })
    }
    return (
        <div>
            <h3>Form</h3>
            <input 
                type="text" 
                name="name"
                value={formData.name} 
                placeholder='Enter your name'
                onChange={handleChange}/> 
            <input 
                type="number" 
                name="id"
                value={formData.id}
                placeholder='Enter ID'
                onChange={handleChange}/>
            <input 
                type="text" 
                name="city"
                value={formData.city}
                placeholder='Enter city name'
                onChange={handleChange}/>
            <button onClick={handleSubmit}>Submit</button>
        </div>
    )
}

