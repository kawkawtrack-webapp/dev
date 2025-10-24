import { Link } from 'react-router-dom'

function Header() {
  return (
    <div className="navbar bg-base-100 shadow-md sticky top-0 z-50">
      <div className="flex-1">
        <Link to="/" className="btn btn-ghost normal-case text-xl">
          🥗 KawkawTrack
        </Link>
      </div>
      <div className="flex-none gap-2">
        <ul className="menu menu-horizontal px-1 hidden md:flex">
          <li><a href="#features">Features</a></li>
          <li><a href="#activities">Activities</a></li>
          <li><a href="#rewards">Rewards</a></li>
        </ul>
        <Link to="/login" className="btn btn-ghost">Login</Link>
        <Link to="/signup" className="btn btn-primary">Sign Up</Link>
      </div>
    </div>
  )
}

export default Header