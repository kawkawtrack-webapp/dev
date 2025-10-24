import React from 'react';

const Post = ({ post }) => {
  return (
    <div className="bg-gray-100 p-3 rounded-lg">
      <p className="text-sm text-gray-600">By {post.author} on {post.date}</p>
      <p>{post.content}</p>
    </div>
  );
};

export default Post;