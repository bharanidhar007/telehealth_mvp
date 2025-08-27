
import React from 'react';
import App from './App';
import Video from './Video';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
export default function Router(){
  return <BrowserRouter>
    <Routes>
      <Route path="/" element={<App/>}/>
      <Route path="/video" element={<Video/>}/>
    </Routes>
  </BrowserRouter>
}
