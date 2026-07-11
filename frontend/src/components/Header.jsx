import { Menu, X } from 'lucide-react'
import { useState } from 'react'
import { Link, useLocation } from 'react-router-dom'

const navLinks = [
  { label: 'About', href: '/#about' },
  { label: 'Features', href: '/#features' },
  { label: 'Demo', href: '/demo' },
  { label: 'Testimonials', href: '/testimonials' },
  { label: 'Contact', href: '/contact' },
]

export default function Header() {
  const [open, setOpen] = useState(false)
  const location = useLocation()
  const currentPath = location.pathname
  const currentHash = location.hash

  function isActive(link) {
    if (link.label === 'About') {
      return currentPath === '/' && (currentHash === '#about' || currentHash === '')
    }

    return currentPath === link.href
  }

  return (
    <header className="relative z-50 mx-auto flex h-20 max-w-[1400px] items-center justify-between bg-white px-6 lg:px-14">
      <Link to="/#home" className="text-2xl font-bold tracking-tight">
        Codo<span className="text-codo-700">AI</span>
      </Link>

      <button
        className="text-codo-700 md:hidden"
        onClick={() => setOpen(!open)}
        aria-label="Toggle navigation"
      >
        {open ? <X /> : <Menu />}
      </button>

      <nav className={`${open ? 'flex' : 'hidden'} absolute left-4 right-4 top-20 flex-col items-center gap-2 rounded-2xl bg-white p-4 shadow-xl md:static md:flex md:flex-row md:gap-7 md:p-0 md:shadow-none lg:gap-10`}>
        {navLinks.map((link) => (
          <Link
            key={link.label}
            to={link.href}
            onClick={() => setOpen(false)}
            className={`rounded-full px-5 py-1.5 font-semibold text-codo-700 transition hover:bg-codo-50 ${
              isActive(link) ? 'bg-neutral-100 shadow' : ''
            }`}
          >
            {link.label}
          </Link>
        ))}
      </nav>
    </header>
  )
}
