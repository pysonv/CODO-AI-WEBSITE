import { BarChart3, Bot, Zap } from 'lucide-react'

const progress = [['JAVA', '90%'], ['PYTHON', '82%'], ['SQL', '66%']]
const itemAnimation = 'animate-dashboard-item-from-right motion-reduce:animate-none'

export default function Dashboard() {
  return (
    <div className="relative mx-auto mt-10 w-full max-w-xl lg:mt-16">
      <div className="relative z-10 animate-computer-from-right rounded-xl bg-codo-600 p-4 shadow-xl motion-reduce:animate-none sm:p-7">
        <div className="animate-dashboard-container-from-right overflow-hidden rounded-lg bg-white p-2 motion-reduce:animate-none">
          <div className={`${itemAnimation} border-b border-neutral-300 pb-1 text-[11px]`} style={{ animationDelay: '1.3s' }}>Student Dashboard</div>

          <div className="grid grid-cols-[1.1fr_.9fr]">
            <div className={`${itemAnimation} border-r border-neutral-500 p-2 text-[7px] leading-[1.8] sm:p-3 sm:text-[8px]`} style={{ animationDelay: '1.65s' }}>
              <span className="bg-lime-50 p-1 text-codo-500">Program.py</span>
              <pre className="mt-2 whitespace-pre-wrap font-mono">
                <span className="text-blue-600">def</span> <b className="text-codo-600">greet_student</b>(name):{'\n'}
                {'  '}<span className="text-neutral-600">print</span>(<span className="text-green-600">"Welcome to CodoAI!"</span>){'\n'}
                {'  '}<span className="text-neutral-600">print</span>(<span className="text-green-600">"Let's start coding!"</span>){'\n\n'}
                student_name = <span className="text-green-600">"Selvi"</span>{'\n'}
                score = <span className="text-violet-600">95</span>{'\n\n'}
                <span className="text-blue-600">if</span> score &gt;= 90:{'\n'}
                {'  '}<span className="text-neutral-600">print</span>(<span className="text-green-600">"Excellent Performance!"</span>)
              </pre>
            </div>

            <div className="p-2 sm:p-3">
              <b className={`${itemAnimation} flex items-center gap-1 text-[9px] sm:text-[10px]`} style={{ animationDelay: '2.05s' }}>
                <Bot size={16} className="text-emerald-500" />AI Mentor
              </b>
              <p className={`${itemAnimation} my-2 rounded-md bg-emerald-50 p-1.5 text-[6px] text-emerald-600 sm:text-[7px]`} style={{ animationDelay: '2.35s' }}>
                Missing a colon after the function declaration.
              </p>
              <button className={`${itemAnimation} float-right w-2/3 rounded-full bg-neutral-100 text-[7px]`} style={{ animationDelay: '2.6s' }}>Got it!</button>
              <div className="clear-both pt-4 text-[7px]">
                <small className={`${itemAnimation} block`} style={{ animationDelay: '2.85s' }}>Weekly progress</small>
                {progress.map(([label, width], index) => (
                  <div className={`${itemAnimation} mt-2 grid grid-cols-[32px_1fr] items-center`} key={label} style={{ animationDelay: `${3.05 + index * 0.2}s` }}>
                    <span>{label}</span>
                    <i className="h-2 overflow-hidden rounded-full bg-neutral-100">
                      <b className="block h-full rounded-full bg-lime-400" style={{ width }} />
                    </i>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      </div>

      <div className="mx-auto -mt-px h-14 w-4/5 animate-computer-from-right bg-codo-600 [clip-path:polygon(37%_0,63%_0,66%_75%,100%_90%,100%_96%,0_96%,0_90%,34%_75%)] motion-reduce:animate-none" />

      <div className={`absolute -right-2 -top-8 z-20 grid ${itemAnimation} grid-cols-[auto_auto] items-center rounded-xl bg-codo-100/95 px-4 py-2 text-xs`} style={{ animationDelay: '3.75s' }}>
        <Zap className="mr-1 text-amber-400" size={18} fill="currentColor" />
        <b>+12 XP</b>
        <small className="col-start-2 text-codo-700">Challenge solved!</small>
      </div>

      <div className={`absolute bottom-8 left-0 z-20 grid ${itemAnimation} grid-cols-[auto_auto] items-center rounded-xl bg-green-100/95 px-3 py-2 text-xs sm:-left-12`} style={{ animationDelay: '4s' }}>
        <BarChart3 className="row-span-2 mr-1 text-green-600" size={19} />
        <b>95% Placement</b>
        <small className="text-codo-700">success rate</small>
      </div>
    </div>
  )
}
