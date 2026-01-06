import React, { useEffect, useState } from 'react'
import axios from 'axios'

import '../styles/showWrappedBlog.css'

const ShowWrappedBlogs = () => {

    const [blogs, setBlogs] = useState([])

    // useEffect(() => {
    //     axios.get("http://127.0.0.1:8000/showWrappedBlogs/")
    //         .then(response => {
    //             setBlogs(response.data.blogs);
    //         })
    //         .catch(error => {
    //             console.error("API Error:", error)
    //         });
    // }, []);

    // console.log(blogs);

  return (
    <div className="blogs">
      {blogs.length === 0 ? (
        <p>No blogs available</p>
      ) : (
        blogs.map((blog, index) => (
          <div key={index} className="blog-card">
            <div className="items">
              <h2>{blog.title}</h2>
              <p>{blog.description}</p>
            </div>
            <div className="buttons">
              <button className='patch' onClick={handlePatch}>Patch</button>
              <button className='delete'>Delete</button>
            </div>

          </div>
        ))
      )}
    </div>
  );
};

export default ShowWrappedBlogs