import React, { useState } from 'react'
import '../styles/createBlog.css'

import axios from 'axios';

const CreateBlog = () => {

    // axios.post("https://127.0.0.1:8000/createBlog/")

    const [title, setTitle] = useState('')
    const [description, setDescription] = useState('')
    const [summary, setSummary] = useState('')

    const sendData = () => {
        axios.post("http://127.0.0.1:8000/createBlog/", {
            title: title,
            description: description,
            summary: summary
        })
        .then(response => {
            console.log(response.data);
        })
    }

  return (
    <div className="container">
        <div className="fields">
            <div className="inputFields">
                <input type="text" name="title" id="title" class="input" placeholder='Title' onChange={(e) => {setTitle(e.target.value)}}/>
                <textarea name="description" id="description" class="input" placeholder='Description...' onChange={(e) => {setDescription(e.target.value)}}></textarea>
                <textarea name="summary" id="summary" class="input" placeholder='Summary...' onChange={(e) => {setSummary(e.target.value)}}></textarea>
            </div>
            <div className="button">
                <button type="submit"  className='submit' onClick={sendData}>Submit</button>
            </div>
        </div>
    </div>
  )
}

export default CreateBlog