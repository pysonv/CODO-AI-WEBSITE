import { ChevronDown, Facebook, Instagram, Linkedin, Mail, MapPin, Phone, Send, Twitter } from 'lucide-react'
import { useState } from 'react'
import { Link } from 'react-router-dom'
import Chatbot from './Chatbot'
import Header from './Header'
import envelopeArtwork from '../assets/contact/envelope.png'

const contactDetails = [
  { icon: Mail, title: 'Email', value: 'info@codoai.com' },
  { icon: Phone, title: 'Phone', value: '+91 12345 67890' },
  { icon: MapPin, title: 'Location', value: 'Mahabalipuram' },
]

const footerLinks = [
  { label: 'Home', href: '/' },
  { label: 'Features', href: '/#features' },
  { label: 'Demo', href: '/demo' },
  { label: 'Testimonials', href: '/testimonials' },
  { label: 'Contact', href: '/contact' },
]
const platformLinks = ['AI Assistant', 'Practice', 'Courses', 'Code playground']

const initialContact = {
  fullName: '',
  email: '',
  phone: '',
  organization: '',
  purpose: '',
  message: '',
}

function validateContact(form) {
  const nextErrors = {}
  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  const phonePattern = /^[0-9+\-\s]{10}$/

  if (form.fullName.trim().length < 2) nextErrors.fullName = 'Please enter your full name.'
  if (!emailPattern.test(form.email.trim())) nextErrors.email = 'Please enter a valid email address.'
  if (!phonePattern.test(form.phone.trim())) nextErrors.phone = 'Please enter a valid phone number.'
  if (form.organization.trim().length < 2) nextErrors.organization = 'Please enter your college or company.'
  if (!form.purpose) nextErrors.purpose = 'Please select a purpose.'
  if (form.message.trim().length < 10) nextErrors.message = 'Please enter a message with at least 10 characters.'

  return nextErrors
}

function ContactField({ label, placeholder, as = 'input', rows = 5, value, onChange, name, error }) {
  return (
    <label className="block">
      <span className="mb-2 block text-[0.95rem] font-semibold text-neutral-950 sm:text-[1.15rem]">{label}</span>
      {as === 'textarea' ? (
        <textarea
          name={name}
          rows={rows}
          placeholder={placeholder}
          value={value}
          onChange={onChange}
          aria-invalid={Boolean(error)}
          className={`w-full rounded-2xl border bg-white px-4 py-3 text-sm text-neutral-950 outline-none transition placeholder:text-neutral-400 focus:ring-2 sm:px-5 sm:text-[0.98rem] ${
            error ? 'border-red-400 focus:border-red-500 focus:ring-red-100' : 'border-neutral-300 focus:border-codo-600 focus:ring-codo-100'
          }`}
        />
      ) : as === 'select' ? (
        <div className="relative">
          <select
            name={name}
            value={value}
            onChange={onChange}
            aria-invalid={Boolean(error)}
            className={`w-full appearance-none rounded-2xl border bg-white px-4 py-3 text-sm text-neutral-950 outline-none transition focus:ring-2 sm:px-5 sm:text-[0.98rem] ${
              error ? 'border-red-400 focus:border-red-500 focus:ring-red-100' : 'border-neutral-300 focus:border-codo-600 focus:ring-codo-100'
            }`}
          >
            <option value="">{placeholder}</option>
            <option>Request a demo</option>
            <option>General enquiry</option>
            <option>Partnership</option>
            <option>Support</option>
          </select>
          <ChevronDown className="pointer-events-none absolute right-4 top-1/2 -translate-y-1/2 text-neutral-400" size={18} />
        </div>
      ) : (
        <input
          name={name}
          type="text"
          value={value}
          onChange={onChange}
          placeholder={placeholder}
          aria-invalid={Boolean(error)}
          className={`h-[3.25rem] w-full rounded-2xl border bg-white px-4 text-sm text-neutral-950 outline-none transition placeholder:text-neutral-400 focus:ring-2 sm:px-5 sm:text-[0.98rem] ${
            error ? 'border-red-400 focus:border-red-500 focus:ring-red-100' : 'border-neutral-300 focus:border-codo-600 focus:ring-codo-100'
          }`}
        />
      )}
      {error ? <p className="mt-1 text-xs font-medium text-red-500">{error}</p> : null}
    </label>
  )
}

function ContactIllustration() {
  return (
    <div className="relative mx-auto w-full max-w-[24rem] lg:max-w-[28rem]">
      <img alt="Envelope illustration" className="h-auto w-full object-contain" src={envelopeArtwork} />
    </div>
  )
}

export default function ContactPage() {
  const [form, setForm] = useState(initialContact)
  const [errors, setErrors] = useState({})
  const [status, setStatus] = useState('')

  function handleChange(event) {
    const { name, value } = event.target
    setForm((current) => ({ ...current, [name]: value }))
    if (errors[name]) {
      setErrors((current) => {
        const nextErrors = { ...current }
        delete nextErrors[name]
        return nextErrors
      })
    }
  }

  function handleSubmit(event) {
    event.preventDefault()
    const nextErrors = validateContact(form)
    setErrors(nextErrors)

    if (Object.keys(nextErrors).length > 0) {
      setStatus('')
      return
    }

    setStatus('Thanks, your message is ready to send. The backend can connect to this form next.')
  }

  return (
    <div >
      <Header page="contact" />
      <main className="mx-auto flex w-full max-w-[1400px] flex-1 flex-col px-4 pt-1 md:px-10 lg:px-14">
        <section className="grid flex-none items-center gap-6 pt-3 lg:grid-cols-[1fr_.95fr] lg:gap-8">
          <div>
            <h1 className="max-w-2xl text-[80px] font-black leading-[1.02] tracking-[-0.05em] text-neutral-950 sm:text-[3rem] lg:text-[3.4rem]">
              Let&apos;s Connect
            </h1>
            <p className="mt-3 max-w-2xl text-[0.9rem] leading-relaxed text-neutral-700 sm:text-[1rem]">
              Have a question or want to request a demo?
              <br />
              We&apos;d love to hear from you!
            </p>

            <div className="mt-5 space-y-5 sm:mt-7">
              {contactDetails.map((item) => {
                const Icon = item.icon
                return (
                  <div key={item.title} className="flex items-center gap-4 sm:gap-5">
                    <div className="grid size-12 place-items-center rounded-2xl bg-[#b5ddb6] text-codo-600 sm:size-14">
                      <Icon size={26} strokeWidth={1.9} />
                    </div>
                    <div>
                      <p className="text-[1rem] font-semibold leading-none text-neutral-950 sm:text-[1.2rem]">{item.title}</p>
                      <p className="mt-0.5 text-[0.9rem] text-neutral-950 sm:text-[1rem]">{item.value}</p>
                    </div>
                  </div>
                )
              })}
            </div>
          </div>

          <div className="pt-0 lg:pt-0">
            <ContactIllustration />
          </div>
        </section>

        <hr className="mx-2 mt-5 h-0.5px border-0 bg-gray-300 md:h-[0.5px]" />

        <section className="pt-4">
          <h2 className="text-[1.5rem] font-bold tracking-[-0.03em] text-neutral-950 sm:text-[1.9rem]">Send us a message</h2>

          <form onSubmit={handleSubmit} className="mt-4">
            <div className="grid gap-4 md:grid-cols-2 md:gap-x-10 md:gap-y-4">
              <ContactField label="Full Name" name="fullName" placeholder="Enter your full name" value={form.fullName} onChange={handleChange} error={errors.fullName} />
              <ContactField label="Email Address" name="email" placeholder="Enter your email" value={form.email} onChange={handleChange} error={errors.email} />
              <ContactField label="Phone Number" name="phone" placeholder="Enter your phone number" value={form.phone} onChange={handleChange} error={errors.phone} />
              <ContactField label="Organization/Institution" name="organization" placeholder="Enter your college or company" value={form.organization} onChange={handleChange} error={errors.organization} />
              <ContactField label="Purpose" name="purpose" placeholder="Select purpose" as="select" value={form.purpose} onChange={handleChange} error={errors.purpose} />
              <div className="md:col-span-2">
                <ContactField label="Message" name="message" placeholder="Type your message here...." as="textarea" rows={4} value={form.message} onChange={handleChange} error={errors.message} />
              </div>
            </div>

            {status ? <p className="mt-3 rounded-2xl border border-green-200 bg-green-50 px-4 py-3 text-xs font-medium text-green-700">{status}</p> : null}

            <div className="mt-4 flex justify-start">
              <button type="submit" className="inline-flex items-center gap-2 mb-4 rounded-[1.25rem] bg-codo-500 px-5 py-3 text-[0.95rem] font-semibold text-white shadow-[0_10px_0_rgba(118,133,54,0.26),0_12px_24px_rgba(15,23,42,0.18)] transition hover:-translate-y-0.5 hover:bg-codo-600">
                Send message
                <Send size={22} strokeWidth={2.2} />
              </button>
            </div>
          </form>
        </section>
      </main>

      <footer className="shrink-0 bg-codo-600 px-5 py-4 text-white md:px-10 lg:px-16 lg:py-5">
        <div className="mx-auto grid max-w-[1400px] gap-6 lg:grid-cols-[1.2fr_.8fr_.8fr_1fr]">
          <div>
            <Link to="/" className="text-xl font-bold tracking-tight text-black">
              Codo<span className="text-white/85">AI</span>
            </Link>
            <p className="mt-2 max-w-sm text-sm leading-relaxed text-white/95">
              AI-powered coding platform for students, educators, and institutions
            </p>
            <div className="mt-4 flex gap-2">
              {[Linkedin, Facebook, Twitter, Instagram].map((Icon, index) => (
                <span key={index} className="grid size-9 place-items-center rounded-full border border-white/20 bg-white/10 text-white/95">
                  <Icon size={16} />
                </span>
              ))}
            </div>
          </div>

          <div>
            <h3 className="text-sm font-semibold">Quick Links</h3>
            <ul className="mt-2 space-y-1.5 text-sm text-white/90">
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
            <h3 className="text-sm font-semibold">Platform</h3>
            <ul className="mt-2 space-y-1.5 text-sm text-white/90">
              {platformLinks.map((link) => (
                <li key={link}>{link}</li>
              ))}
            </ul>
          </div>

          <div>
            <h3 className="text-sm font-semibold">Contact</h3>
            <ul className="mt-2 space-y-1.5 text-sm text-white/90">
              <li className="flex items-center gap-2"><Mail size={14} /> info@codoai.com</li>
              <li className="flex items-center gap-2"><Phone size={14} /> +91 12345 67890</li>
              <li className="flex items-center gap-2"><MapPin size={14} /> Mahabalipuram</li>
            </ul>
          </div>
        </div>

        <p className="mt-3 text-center text-xs font-semibold text-white/95">&copy; 2026 codoAI. All rights reserved</p>
      </footer>

      <Chatbot />
    </div>
  )
}
