import { ArrowRight, Facebook, Instagram, Linkedin, Mail, MapPin, Phone, Quote, Star, Twitter, UserRound } from 'lucide-react'
import { Link, useNavigate } from 'react-router-dom'
import Chatbot from './Chatbot'
import Header from './Header'

const testimonials = Array.from({ length: 6 }, () => ({
  quote: 'codoAI has completely changed the way i practice coding.the AI mentor gives instant feedback and helps me improve every single day.',
  name: 'Karthik R',
  role: 'B.Tech student',
}))

const footerLinks = [
  { label: 'Home', href: '/' },
  { label: 'Features', href: '/#features' },
  { label: 'Demo', href: '/demo' },
  { label: 'Testimonials', href: '/testimonials' },
  { label: 'Contact', href: '/contact' },
]

const platformLinks = ['AI Assistant', 'Practice', 'Courses', 'Code playground']

function TestimonialCard({ quote, name, role }) {
  return (
    <article className="flex h-full min-h-[320px] flex-col overflow-hidden rounded-[1.75rem] border border-neutral-300 bg-white">
      <div className="flex items-start justify-between px-4 pt-4 sm:px-5 sm:pt-5">
        <div className="grid size-14 place-items-center rounded-[1rem] bg-neutral-100 shadow-sm sm:size-16">
          <Quote className="text-codo-600" size={30} strokeWidth={2.4} />
        </div>

        <div className="flex gap-0.5 pt-1 text-[#f6b84f] sm:gap-1">
          {Array.from({ length: 5 }).map((_, index) => (
            <Star key={index} size={26} className="fill-current sm:size-7" strokeWidth={1.8} />
          ))}
        </div>
      </div>

      <p className="px-4 pt-3 text-[0.82rem] leading-[1.4] text-neutral-800 sm:px-5 sm:text-[0.9rem]">
        {quote}
      </p>

      <div className="mt-auto flex items-center gap-3 border-t border-neutral-300 bg-[#e7e7e7] px-3 py-3 sm:px-4">
        <div className="grid size-14 shrink-0 place-items-center rounded-full bg-[#d7eaf6] shadow-[inset_0_0_0_2px_rgba(255,255,255,0.9)] sm:size-[4rem]">
          <UserRound className="text-[#6b4a20]" size={30} strokeWidth={1.8} />
        </div>

        <div>
          <p className="text-[0.92rem] font-semibold tracking-[-0.02em] text-neutral-950 sm:text-[1rem]">{name}</p>
          <p className="text-[0.82rem] text-neutral-800 sm:text-[0.92rem]">{role}</p>
        </div>
      </div>
    </article>
  )
}

export default function TestimonialsPage() {
  const navigate = useNavigate()

  return (
    <div>
      <Header page="testimonials" />

      <main className="mx-auto flex w-full max-w-[1280px] flex-1 flex-col px-4 pb-12 pt-4 md:px-8 lg:px-14 lg:pb-16 lg:pt-5">
        <section className="pt-6 text-center lg:pt-8">
          <div className="mx-auto w-fit rounded-full bg-neutral-100 px-6 py-2.5 text-[0.82rem] font-semibold text-codo-600 shadow-sm sm:px-8 sm:text-[0.95rem]">
            Loved by Students and Educators
          </div>

          <h1 className="mt-4 text-[2rem] font-black tracking-[-0.05em] text-neutral-950 sm:text-[2.45rem] lg:text-[2.9rem]">
            What Our <span className="text-codo-400">Users</span> Say
          </h1>
        </section>

        <section className="mt-8 grid gap-5 md:grid-cols-2 lg:grid-cols-3 lg:gap-x-6 lg:gap-y-6">
          {testimonials.map((item, index) => (
            <TestimonialCard key={`${item.name}-${index}`} {...item} />
          ))}
        </section>

        <section className="relative z-20 mt-8 rounded-[1.25rem] border border-neutral-300 bg-neutral-100 px-5 py-4 shadow-[0_1px_0_rgba(15,23,42,0.03)] sm:px-7 sm:py-5 lg:px-8">
          <div className="flex flex-col items-center gap-3 text-center">
            <div className="max-w-3xl">
              <h2 className="text-[1.35rem] font-black leading-tight tracking-[-0.04em] text-neutral-950 sm:text-[1.65rem]">
                Join Thousands of <span className="text-codo-700">Happy Learners</span>
              </h2>
              <p className="mt-1.5 text-[0.82rem] font-semibold leading-relaxed text-neutral-700 sm:text-[0.9rem]">
                Start your Learning journey in codoAI and take your Skills to the next level
              </p>
            </div>

            <Link
              to="/demo"
              className="relative z-30 inline-flex w-full max-w-[13rem] cursor-pointer pointer-events-auto items-center justify-center gap-2 rounded-[1.25rem] bg-codo-500 px-5 py-3.5 text-[0.88rem] font-semibold text-white shadow-[0_10px_0_rgba(118,133,54,0.26),0_10px_20px_rgba(15,23,42,0.12)] transition hover:-translate-y-0.5 hover:bg-codo-600"
            >
              Try Codo AI
              <ArrowRight size={20} />
            </Link>
          </div>
        </section>
      </main>

      <footer className="shrink-0 bg-codo-600 px-5 py-3.5 text-white md:px-10 lg:px-16 lg:py-4">
        <div className="mx-auto grid max-w-[1400px] gap-4 lg:grid-cols-[1.2fr_.8fr_.8fr_1fr]">
          <div>
            <Link to="/" className="text-lg font-bold tracking-tight text-black">
              Codo<span className="text-white/85">AI</span>
            </Link>
            <p className="mt-1.5 max-w-sm text-[0.82rem] leading-relaxed text-white/95">
              AI-powered coding platform for students , educators, and institutions
            </p>
            <div className="mt-2.5 flex gap-2">
              {[Linkedin, Facebook, Twitter, Instagram].map((Icon, index) => (
                <span key={index} className="grid size-9 place-items-center rounded-full border border-white/20 bg-white/10 text-white/95">
                  <Icon size={16} />
                </span>
              ))}
            </div>
          </div>

          <div>
            <h3 className="text-[0.85rem] font-semibold">Quick Links</h3>
            <ul className="mt-1.5 space-y-1 text-[0.82rem] text-white/90">
              {footerLinks.map((link) => (
                <li key={link.label}>
                  <Link className="transition hover:text-white" to={link.href}>
                    {link.label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          <div>
            <h3 className="text-[0.85rem] font-semibold">Platform</h3>
            <ul className="mt-1.5 space-y-1 text-[0.82rem] text-white/90">
              {platformLinks.map((link) => (
                <li key={link}>{link}</li>
              ))}
            </ul>
          </div>

          <div>
            <h3 className="text-[0.85rem] font-semibold">Contact</h3>
            <ul className="mt-1.5 space-y-1 text-[0.82rem] text-white/90">
              <li className="flex items-center gap-2"><Mail size={15} /> info@codoai.com</li>
              <li className="flex items-center gap-2"><Phone size={15} /> +91 12345 67890</li>
              <li className="flex items-center gap-2"><MapPin size={15} /> Mahabalipuram</li>
            </ul>
          </div>
        </div>

        <p className="mt-2 text-center text-[0.7rem] font-semibold text-white/95">&copy; 2026 codoAI. All rights reserved</p>
      </footer>

      <Chatbot />
    </div>
  )
}
