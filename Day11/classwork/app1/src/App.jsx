import { Route, Routes } from "react-router"
import Home from './pages/home'
import Profile from './pages/Profile'
import Orders from './pages/Orders'
// import navbar from './components/navbar'
// import './App.css'

function App() {
  return (
    <>
    <Routes>
          <Route path="/home" element={<Home />} />
          <Route path="/profile" element={<Profile />} />
          <Route path="/orders" element={<Orders />} />
    </Routes>
    </>
  )
}

export default App
