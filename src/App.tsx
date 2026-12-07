import { useState } from 'react'

const API = 'http://127.0.0.1:8000/api'

type Message = { role: 'user' | 'assistant'; text: string }

export default function App() {
  const [language, setLanguage] = useState<'fa' | 'en'>('fa')
  const [messages, setMessages] = useState<Message[]>([])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)

  async function send() {
    const message = input.trim()
    if (!message || loading) return
    setMessages(current => [...current, { role: 'user', text: message }])
    setInput('')
    setLoading(true)

    try {
      const response = await fetch(`${API}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message }),
      })
      const data = await response.json()
      if (!response.ok) throw new Error(data.detail)
      setMessages(current => [...current, { role: 'assistant', text: data.message }])
    } catch (error) {
      setMessages(current => [
        ...current,
        { role: 'assistant', text: error instanceof Error ? error.message : 'خطا در اتصال' },
      ])
    } finally {
      setLoading(false)
    }
  }

  const fa = language === 'fa'
  return (
    <main className="app" dir={fa ? 'rtl' : 'ltr'}>
      <aside>
        <h1>Muns</h1>
        <button onClick={() => setMessages([])}>{fa ? 'گفتگوی جدید' : 'New chat'}</button>
      </aside>
      <section className="chat">
        <header>
          <strong>{fa ? 'دستیار خوتای' : 'Muns assistant'}</strong>
          <button onClick={() => setLanguage(fa ? 'en' : 'fa')}>
            {fa ? 'English' : 'فارسی'}
          </button>
        </header>
        <div className="messages">
          {messages.map((item, index) => (
            <article className={item.role} key={index}>{item.text}</article>
          ))}
          {loading && <article className="assistant">...</article>}
        </div>
        <form onSubmit={event => { event.preventEvent?.(); event.preventDefault(); void send() }}>
          <input
            value={input}
            onChange={event => setInput(event.target.value)}
            placeholder={fa ? 'پیامت را بنویس…' : 'Write a message…'}
          />
          <button type="submit" disabled={loading}>{fa ? 'ارسال' : 'Send'}</button>
        </form>
      </section>
    </main>
  )
}
