import { ArrowRight, Bot, MessageCircle,  X } from 'lucide-react'
import { useEffect, useRef, useState } from 'react'

const welcomeMessage = {
  role: 'assistant',
  text: "Hi! 👋 I'm your AI coding assistant. Ask me anything about CodoAI or get help with a coding problem!",
}

export default function Chatbot() {
  const [isOpen, setIsOpen] = useState(false)
  const [input, setInput] = useState('')
  const [messages, setMessages] = useState([welcomeMessage])
  const inputRef = useRef(null)
  const messagesRef = useRef(null)

  useEffect(() => {
    if (isOpen) inputRef.current?.focus()
  }, [isOpen])

  useEffect(() => {
    messagesRef.current?.scrollTo({
      top: messagesRef.current.scrollHeight,
      behavior: 'smooth',
    })
  }, [messages])

  async function sendMessage(event) {
  event.preventDefault();

  const message = input.trim();
  if (!message) return;

  // Show user's message immediately
  setMessages((current) => [
    ...current,
    { role: "user", text: message },
  ]);

  setInput("");

  try {
    const response = await fetch("http://127.0.0.1:8000/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        message: message,
      }),
    });

    const data = await response.json();

    setMessages((current) => [
      ...current,
      {
        role: "assistant",
        text: data.reply,
      },
    ]);
  } catch (error) {
    setMessages((current) => [
      ...current,
      {
        role: "assistant",
        text: "Sorry! Unable to connect to the server.",
      },
    ]);
  }
}

  return (
    <aside className="fixed bottom-5 right-5 z-[100] flex flex-col items-end sm:bottom-7 sm:right-7">
      <section
        aria-hidden={!isOpen}
        aria-label="CodoAI Assistant"
        className={`mb-4 flex max-h-[min(520px,calc(100vh-120px))] w-[calc(100vw-40px)] max-w-[390px] origin-bottom-right flex-col overflow-hidden rounded-3xl border border-codo-100 bg-[#fbfcf8] shadow-2xl transition duration-300 ${
          isOpen ? 'visible translate-y-0 scale-100 opacity-100' : 'invisible translate-y-4 scale-95 opacity-0'
        }`}
      >
        <header className="flex items-center gap-3 border-b border-neutral-200 px-5 py-4">
          <span className="grid size-14 shrink-0 place-items-center rounded-full bg-codo-400 text-white">
            <Bot size={29} />
          </span>
          <div className="min-w-0 flex-1">
            <h2 className="font-semibold text-neutral-800">CodoAI Assistant</h2>
            <p className="flex items-center gap-2 text-sm text-neutral-500">
              <span className="size-2.5 rounded-full bg-green-500 shadow-[0_0_0_3px_#dcfce7]" />
              Online
            </p>
          </div>
          <button
            type="button"
            onClick={() => setIsOpen(false)}
            className="rounded-full p-2 text-neutral-500 transition hover:bg-neutral-100 hover:text-neutral-900"
            aria-label="Close chatbot"
          >
            <X size={23} />
          </button>
        </header>

        <div ref={messagesRef} className="flex min-h-40 flex-1 flex-col gap-3 overflow-y-auto px-5 py-4">
          {messages.map((message, index) => (
            <div
              key={`${message.role}-${index}`}
              className={`max-w-[88%] rounded-2xl px-4 py-3 text-sm leading-relaxed ${
                message.role === 'user'
                  ? 'ml-auto rounded-br-md bg-codo-600 text-white'
                  : 'rounded-bl-md bg-white text-neutral-700 shadow-sm'
              }`}
            >
              {message.text}
            </div>
          ))}
        </div>

        <form onSubmit={sendMessage} className="flex gap-2 px-4 pb-4">
          <label htmlFor="chat-message" className="sr-only">Ask CodoAI anything</label>
          <input
            ref={inputRef}
            id="chat-message"
            value={input}
            onChange={(event) => setInput(event.target.value)}
            placeholder="Ask me anything"
            autoComplete="off"
            className="min-w-0 flex-1 rounded-full border border-neutral-300 bg-white px-5 py-3 text-sm outline-none transition placeholder:text-neutral-400 focus:border-codo-500 focus:ring-2 focus:ring-codo-100"
          />
          <button
            type="submit"
            className="grid size-12 shrink-0 place-items-center rounded-xl bg-codo-400 text-white transition hover:bg-codo-600 disabled:cursor-not-allowed disabled:opacity-50"
            disabled={!input.trim()}
            aria-label="Send message"
          >
            <ArrowRight size={24} />
          </button>
        </form>
      </section>

      <button
        type="button"
        onClick={() => setIsOpen((current) => !current)}
        className="group relative grid size-16 place-items-center rounded-full bg-codo-700 text-white shadow-[0_10px_30px_#516f2566] transition hover:-translate-y-1 hover:bg-codo-600 focus:outline-none focus:ring-4 focus:ring-codo-100"
        aria-label={isOpen ? 'Close CodoAI Assistant' : 'Open CodoAI Assistant'}
        aria-expanded={isOpen}
      >
        {isOpen ? <X size={30} /> : <MessageCircle size={32} />}
        
      </button>
    </aside>
  )
}
