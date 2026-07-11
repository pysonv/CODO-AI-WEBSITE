import { Play } from 'lucide-react'
import { useState } from 'react'
import Chatbot from './Chatbot'
import Header from './Header'

const initialForm = {
  fullName: '',
  email: '',
  phone: '',
  organization: '',
}

function validateDemo(form) {
  const nextErrors = {}
  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  const phonePattern = /^[0-9+\-\s]{10}$/

  if (form.fullName.trim().length < 2) nextErrors.fullName = 'Please enter your full name.'
  if (!emailPattern.test(form.email.trim())) nextErrors.email = 'Please enter a valid email address.'
  if (!phonePattern.test(form.phone.trim())) nextErrors.phone = 'Please enter a valid phone number.'
  if (form.organization.trim().length < 2) nextErrors.organization = 'Please enter your college or company.'

  return nextErrors
}

function DemoField({ label, name, placeholder, value, onChange, error, type = 'text' }) {
  return (
    <label className="block">
      <span className="mb-2 block text-[0.95rem] font-semibold text-neutral-950 sm:text-[1.15rem]">{label}</span>
      <input
        name={name}
        type={type}
        value={value}
        onChange={onChange}
        placeholder={placeholder}
        aria-invalid={Boolean(error)}
        className={`h-[3.5rem] w-full rounded-2xl border bg-white px-4 text-sm text-neutral-950 outline-none transition placeholder:text-neutral-400 focus:ring-2 sm:px-5 sm:text-[0.98rem] ${
          error ? 'border-red-400 focus:border-red-500 focus:ring-red-100' : 'border-neutral-400 focus:border-codo-600 focus:ring-codo-100'
        }`}
      />
      {error ? <p className="mt-1 text-xs font-medium text-red-500">{error}</p> : null}
    </label>
  )
}

export default function DemoPage() {
  const [form, setForm] = useState(initialForm)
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
    const nextErrors = validateDemo(form)
    setErrors(nextErrors)

    if (Object.keys(nextErrors).length > 0) {
      setStatus('')
      return
    }

    setStatus('Your demo request looks good. The backend can connect to this form next.')
  }

  return (
    <div>
      <Header page="demo" />
      <main className="mx-auto flex w-full max-w-[1200px] flex-1 flex-col px-5 pb-3 pt-2 md:px-10 lg:px-16">
        <section className="pt-2 md:pt-4">
          <h1 className="max-w-4xl text-[1.95rem] font-bold leading-tight tracking-[-0.04em] text-neutral-950 sm:text-[2.35rem] lg:text-[2.9rem]">
            Watch <span className="text-codo-700">CodoAI</span> in Action
          </h1>
          <p className="mt-2 max-w-3xl text-[0.88rem] leading-relaxed text-neutral-700 sm:text-[1rem]">
            See how our AI-powered platform helps students learn, practice, and get placement ready.
          </p>
        </section>

        <form onSubmit={handleSubmit} className="mt-5 rounded-[1.25rem] border border-neutral-400 bg-white px-4 py-4 shadow-[0_18px_40px_rgba(15,23,42,0.04)] sm:px-6 lg:px-8 lg:py-5">
          <div className="mx-auto max-w-3xl text-center">
            <h2 className="text-[1.25rem] font-bold tracking-tight text-neutral-950 sm:text-[1.55rem]">Fill in your details to try out the Demo</h2>
            <p className="mt-1 text-[0.8rem] text-neutral-700 sm:text-[0.95rem]">Create your demo account and explore CodoAI in action</p>
          </div>

          <div className="mt-5 grid gap-4 md:grid-cols-2 md:gap-x-8 md:gap-y-4 lg:mt-6">
            <DemoField
              label="Full Name"
              name="fullName"
              placeholder="Enter your full name"
              value={form.fullName}
              onChange={handleChange}
              error={errors.fullName}
            />
            <DemoField
              label="Email Address"
              name="email"
              placeholder="Enter your email"
              type="email"
              value={form.email}
              onChange={handleChange}
              error={errors.email}
            />
            <DemoField
              label="Phone Number"
              name="phone"
              placeholder="Enter your phone number"
              type="tel"
              value={form.phone}
              onChange={handleChange}
              error={errors.phone}
            />
            <DemoField
              label="Organization/Institution"
              name="organization"
              placeholder="Enter your college or company"
              value={form.organization}
              onChange={handleChange}
              error={errors.organization}
            />
          </div>

          {status ? (
            <p className="mt-3 rounded-2xl border border-green-200 bg-green-50 px-4 py-3 text-center text-xs font-medium text-green-700">
              {status}
            </p>
          ) : null}

          <div className="mt-5 flex justify-center">
            <button
              type="submit"
              className="inline-flex min-w-[13rem] items-center justify-center gap-3 rounded-[1.35rem] bg-codo-500 px-6 py-4 text-[0.98rem] font-semibold text-white shadow-[0_12px_0_rgba(118,133,54,0.26),0_10px_22px_rgba(15,23,42,0.14)] transition hover:-translate-y-0.5 hover:bg-codo-600 sm:min-w-[16rem] sm:text-[1.05rem]"
            >
              <Play className="fill-white text-white" size={22} />
              Let&apos;s try it out
            </button>
          </div>
        </form>
      </main>
      <Chatbot />
    </div>
  )
}
