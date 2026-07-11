import mentorIcon from '../assets/features/mentor.svg'
import chatbotIcon from '../assets/features/chatbot.svg'
import placementprepIcon from '../assets/features/placementprep.svg'
import assessmentsIcon from '../assets/features/assessments.svg'
import analyticsIcon from '../assets/features/analytics.svg'
import challengesIcon from '../assets/features/challenges.svg'

const features = [
  [mentorIcon, 'AI Coding Mentor', 'Get real-time hints, code reviews and personalized guidance from an AI that adapts to your learning style.'],
  [challengesIcon, 'Coding Challenges', '500+ curated problems across difficulty levels, company-specific sets and competitive programming tracks.'],
  [analyticsIcon, 'Analytics Dashboard', 'Track student programs, identify weak areas and get actionable insights with beautiful visual reports.'],
  [assessmentsIcon, 'Assessments', 'Create proctored coding tests with auto-evaluation, plagiarism detection and instant leaderboards.'],
  [placementprepIcon, 'Placement prep', 'Mock interviews, resume builder, company-specific prep tracks and direct college-recruiter connection.'],
  [chatbotIcon, 'AI Chatbot', 'Ask anything - from debugging help to concept explanation - available 24/7 inside every challenge.'],
]

export default function Features() {
  return (
    <section id="features" className="mx-auto max-w-[1250px] px-5 py-20 md:px-10 lg:py-24">
      <div className="mb-14 text-center lg:mb-20">
        <span className="rounded-full bg-neutral-100 px-10 py-1.5 text-sm text-codo-600 sm:px-20">Everything you need</span>
        <h2 className="mt-2 text-3xl font-bold tracking-tight sm:text-4xl">One Platform. Every tool.</h2>
        <p className="mt-2 text-sm sm:text-base">From first lesson to first job - CodoAI covers the complete student journey.</p>
      </div>
      <div className="grid gap-8 md:grid-cols-2 lg:grid-cols-3 lg:gap-x-12 lg:gap-y-16">
        {features.map(([icon, title, text]) => (
          <article
            key={title}
            className="flex min-h-72 flex-col items-center rounded-[2rem] border border-neutral-300 bg-white px-7 py-8 text-center shadow-[0_1px_0_rgba(15,23,42,0.03)] transition duration-300 hover:-translate-y-1 hover:border-codo-500 hover:shadow-[0_20px_40px_rgba(120,155,62,0.12)]"
          >
            <div className="mb-5 flex h-28 w-28 items-center justify-center">
              <img alt={title} className="max-h-full max-w-full object-contain" src={icon} />
            </div>
            <h3 className="mb-3 text-[1.35rem] font-semibold leading-tight text-neutral-950">{title}</h3>
            <p className="max-w-[18rem] text-sm leading-snug text-neutral-700">{text}</p>
          </article>
        ))}
      </div>
    </section>
  )
}
