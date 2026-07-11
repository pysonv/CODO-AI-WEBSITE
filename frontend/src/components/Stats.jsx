import { Code2, MonitorUp, Trophy, Users } from 'lucide-react'

const stats = [
  [Users, '#11bb70', '10,000+', 'Students'],
  [Code2, '#18a8d0', '500+', 'Coding Challenges'],
  [MonitorUp, '#a76bff', '50+', 'Partner Colleges'],
  [Trophy, '#ffac32', '95%', 'Placement Success'],
]

export default function Stats() {
  return (
    <section className="bg-codo-600 px-5 py-16 lg:px-12 lg:py-20">
      <div className="mx-auto grid max-w-[1100px] grid-cols-2 gap-4 md:gap-8 lg:grid-cols-4 lg:gap-20">
        {stats.map(([Icon, color, value, label]) => (
          <div className="flex min-h-32 flex-col items-center justify-center rounded-2xl bg-white shadow-[2px_4px_2px_#263c1499]" key={label}>
            <Icon color={color} size={26} />
            <b className="mt-1 text-xl sm:text-2xl">{value}</b>
            <span className="text-center text-[10px] text-codo-600 sm:text-xs">{label}</span>
          </div>
        ))}
      </div>
    </section>
  )
}
