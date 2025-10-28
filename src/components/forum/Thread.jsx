import React from 'react';
import Post from './Post';

const Thread = ({ thread }) => {
  return (
    <div className="bg-white p-4 rounded-lg shadow-md">
      <h2 className="text-xl font-semibold">{thread.title}</h2>
      <p className="text-sm text-gray-500">By {thread.author} on {thread.date}</p>
      <div className="mt-4 space-y-2">
        {thread.posts.map((post) => (
          <Post key={post.id} post={post} />
        ))}
      </div>
    </div>
  );
};

export default Thread;