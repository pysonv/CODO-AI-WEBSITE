import { Check } from 'lucide-react'
import Dashboard from './Dashboard'

const benefits = ['AI Coding Mentor', 'Coding Challenges', 'Placement Ready', 'Analytics Dashboard']

export default function Hero() {
  return (
    <section id="about" className="mx-auto grid min-h-[675px] max-w-[1400px] items-center gap-10 px-5 py-12 md:px-10 lg:grid-cols-[1.08fr_.92fr] lg:gap-14 lg:px-16">
      <div>
        <div className="mb-10 flex w-fit items-center gap-4 rounded-full bg-neutral-100 py-2.5 pl-2.5 pr-5 text-xs shadow sm:gap-8 sm:text-base lg:mb-12">
          <span className="size-4 rounded-full bg-[#829762]" />
          AI-powered coding ecosystem—now live
        </div>
        <h1 className="mb-7 text-[36px] font-bold leading-[1.15] tracking-[-1.5px] text-neutral-700 sm:text-5xl">
          AI-Powered Coding Platform
          <strong className="block text-codo-400">for Students, Colleges &amp; Organization</strong>
        </h1>
        <p className="mb-8 max-w-2xl text-base leading-relaxed text-neutral-500">
          Practice coding with an AI mentor, conduct assessments, track performance, and prepare students for placements—all in one intelligent platform.
        </p>
        <div className="flex">
          <a href="/demo" className="min-w-52 rounded-full bg-codo-600 px-7 py-4 text-center text-xl font-semibold text-white shadow-md transition hover:-translate-y-0.5 hover:bg-codo-700">Watch Demo</a>
        </div>
        <div className="mt-8 grid gap-5 sm:grid-cols-2">
          {benefits.map((item) => (
            <span className="flex items-center gap-2" key={item}>
              <Check className="rounded-full bg-green-500 p-0.5 text-white" size={16} strokeWidth={4} />
              {item}
            </span>
          ))}
        </div>
      </div>
      <Dashboard />
    </section>
  )
}
