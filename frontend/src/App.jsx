import { Route, Routes, useLocation } from 'react-router-dom'
import { useEffect } from 'react'
import Features from './components/Features'
import DemoPage from './components/DemoPage'
import ContactPage from './components/ContactPage'
import Header from './components/Header'
import Hero from './components/Hero'
import Stats from './components/Stats'
import Chatbot from './components/Chatbot'
import TestimonialsPage from './components/TestimonialsPage'

export default function App() {
  const location = useLocation()
  useEffect(() => {
    if (location.hash) {
      const element = document.getElementById(location.hash.slice(1))
      if (element) {
        element.scrollIntoView({ behavior: 'smooth', block: 'start' })
      }
    } else {
      window.scrollTo({ top: 0, behavior: 'smooth' })
    }
  }, [location.pathname, location.hash])

  return (
    <Routes>
      <Route
        path="/"
        element={
          <>
            <Header page="home" />
            <main id="home">
              <Hero />
              <section className="bg-neutral-100 px-5 py-5 text-center text-neutral-700">
                <p className="mb-4">Trusted by students across leading institutions</p>
                <div className="flex flex-wrap justify-center gap-x-8 gap-y-2">
                  {['IIT Madras', 'VIT Vellore', 'NIT Trichy', 'SRM Chennai', 'Anna Univ.'].map((name) => (
                    <span key={name}>{name}</span>
                  ))}
                </div>
              </section>
              <Features />
              <Stats />
            </main>
            <footer id="footer" className="py-6 text-center text-xs text-codo-700">
              &copy; 2026 CodoAI. Build skills. Shape futures.
            </footer>
            <Chatbot />
          </>
        }
      />
      <Route path="/demo" element={<DemoPage />} />
      <Route path="/contact" element={<ContactPage />} />
      <Route path="/testimonials" element={<TestimonialsPage />} />
    </Routes>
  )
}
