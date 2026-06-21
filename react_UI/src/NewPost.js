import React, { useState } from "react";
import './NewPost.css'

const BASE_URL = 'http://localhost:8000/'

function NewPost() {

  const [image, setImage] = useState(null)
  const [creator, setCreator] = useState('')
  const [title, setTitle] = useState('')
  const [text, setText] = useState('')

  const handleImageUpload = (e) => {
    if (e.target.files[0]) {
      setImage(e.target.files[0])
    }
  }

  const handleCreate = (e) => {
    e?.preventDefault()

    const formData = new FormData()
    formData.append('image', image)

    const requestOptions = {
      method: 'POST',
      body: formData
    }

    fetch(BASE_URL + 'post/image', requestOptions)
      .then(response => {
        if (response.ok) {
          return response.json()
        }
        throw response
      })
      .then(data => {
        createPost(data.filename)
      })
      .catch(error => {
        console.log(error);
      })
      .finally(() => {
        setImage(null)
        document.getElementById('fileInput').value = null
      })
  }

  const createPost = (imageUrl) => {
    const json_string = JSON.stringify({
      'image_url': imageUrl,
      'title': title,
      'content': text,
      'creator': creator
    })

    const requestOptions = {
      method: 'POST',
      headers: new Headers({
        'Content-Type': 'application/json'
      }),
      body: json_string
    }

    fetch(BASE_URL + 'post', requestOptions)
      .then(response => {
        if (response.ok) {
          return response.json()
        }
        throw response
      })
      .then(data => {
        window.location.reload()
        window.scrollTo(0, 0)
      })
      .catch(error => {
        console.log(error);
      })
  }

  return (
    <div className="newpost_content">

      {/* File upload */}
      <div className="newpost_image">
        <label htmlFor="fileInput">
          {image ? '✓ Change photo' : '+ Upload photo'}
        </label>
        <input type="file" id="fileInput" onChange={handleImageUpload} />
        {image && (
          <span className="file_name">{image.name}</span>
        )}
      </div>

      {/* Creator + Title row */}
      <div className="newpost_row">
        <input
          type="text"
          placeholder="Your name"
          onChange={(e) => setCreator(e.target.value)}
          value={creator}
        />
        <input
          className="newpost_title_input"
          type="text"
          placeholder="Story title"
          onChange={(e) => setTitle(e.target.value)}
          value={title}
        />
      </div>

      {/* Content textarea */}
      <textarea
        rows='8'
        placeholder="Tell your story…"
        onChange={(e) => setText(e.target.value)}
        value={text}
      />

      <button className="create_button" onClick={handleCreate}>Publish</button>

    </div>
  )
}

export default NewPost
