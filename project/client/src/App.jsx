import React from 'react'
import { BrowserRouter, Routes,Route } from 'react-router-dom'
import Login from './components/Login'
import Register from "./components/Register"
import Home from './components/Home'
import Navbar from './components/Navbar'

export default function App() {
  return (
    <div>
      <BrowserRouter>
       <Navbar/>
        <Routes>
          <Route path='/' element={<Home/>}/>
          <Route path='/register' element={<Register/>}/>
          <Route path='/login' element={<Login/>}/>
        </Routes>
      </BrowserRouter>
    </div>
  )
}