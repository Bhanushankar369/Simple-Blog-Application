import React from 'react'
import CreateBlog from './components/CreateBlog'
import ShowBlogs from './components/ShowBlogs'
import ShowWrappedBlogs from './components/ShowWrappedBlogs'

import './App.css'

const App = () => {
  return (
    <div className="page">
      <h1 className='heading'>Blog Application</h1>
      <CreateBlog/>
      <div className="blogsFlow">
        <h3 className="blogs">Published Blogs</h3>
        <ShowWrappedBlogs/>
      </div>
    </div>
  )
}

export default App