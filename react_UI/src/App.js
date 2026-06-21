import './App.css';
import React, { useEffect, useState } from 'react';
import Post from './Post';
import NewPost from './NewPost';

const BASE_URL = 'http://localhost:8000/'

function App() {

  const [posts, setPosts] = useState([])

  useEffect(() => {
    fetch(BASE_URL + 'post/all')
      .then(response => {
        const json = response.json()
        console.log(json);
        if (response.ok) {
          return json
        }
        throw response
      })
      .then(data => {
        return data.reverse()
      })
      .then(data => {
        setPosts(data)
      })
      .catch(error => {
        console.log(error);
        alert(error)
      })
  }, [])

  return (
    <div className="App">

      <header className="blog_header">
        <div className="blog_title">Open City Blog</div>
        <div className="blog_tagline">Stories from the streets</div>
      </header>

      <div className='app_posts'>
        {posts.length === 0 ? (
          <div className="posts_empty">
            <div className="blog_tagline">No posts yet</div>
            <p>Be the first to share a story.</p>
          </div>
        ) : (
          posts.map(post => (
            <Post key={post.id} post={post} />
          ))
        )}
      </div>

      <div className='new_post'>
        <div className="new_post_heading">Write a story</div>
        <NewPost />
      </div>

    </div>
  );
}

export default App;
