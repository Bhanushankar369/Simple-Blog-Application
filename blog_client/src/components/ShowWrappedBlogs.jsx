import React, { useEffect, useState } from 'react'
import axios from 'axios'

const ShowWrappedBlogs = () => {

    const [blogs, setBlogs] = useState([])

    useEffect(() => {
        axios.get("http://127.0.0.1:8000/showWrappedBlogs/")
            .then(response => {
                setBlogs(response.data.blogs);
            })
            .catch(error => {
                console.error("API Error:", error)
            });
    }, []);

    console.log(blogs);

  return (
    <div className="blogs">
      {blogs.length === 0 ? (
        <p>No blogs available</p>
      ) : (
        blogs.map((blog, index) => (
          <div key={index} className="blog-card">
            <h2>{blog.title}</h2>
            <p>{blog.description}</p>
          </div>
        ))
      )}
    </div>
  );
};

export default ShowWrappedBlogs