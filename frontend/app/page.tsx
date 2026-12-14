'use client'

import { useEffect, useState } from 'react'
import { motion } from 'framer-motion'
import CountrySelector from './components/CountrySelector'
import ChatBox from './components/ChatBox'
import QuickActions from './components/QuickActions'
import { createRequestScope } from './request-scope.mjs'

interface Message {
  text: string
  isUser: boolean
}

export default function Home() {
  const [selectedCountry, setSelectedCountry] = useState('India')
  const [messages, setMessages] = useState<Message[]>([])
  const [isTyping, setIsTyping] = useState(false)

  const [requests] = useState(createRequestScope)
  useEffect(() => () => requests.cancel(), [requests])

  const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

  const changeCountry = (country: string) => {
    if (country === selectedCountry) return
    requests.cancel()
    setSelectedCountry(country)
    setMessages([])
    setIsTyping(false)
  }

  const runRequest = (
    task: (signal: AbortSignal) => Promise<string>,
    fallback: string,
    userMessage?: string,
  ): boolean => {
    const request = requests.start()
    if (!request) return false
    if (userMessage !== undefined) setMessages(prev => [...prev, { text: userMessage, isUser: true }])
    setIsTyping(true)
    const appendReply = (text: string) => {
      if (requests.isCurrent(request)) setMessages(prev => [...prev, { text, isUser: false }])
    }
    void (async () => {
      try {
        const text = await task(request.signal)
        if (typeof text !== 'string' || !text.trim()) throw new Error('Empty response')
        appendReply(text)
      } catch {
        appendReply(fallback)
      } finally {
        if (requests.finish(request)) setIsTyping(false)
      }
    })()
    return true
  }

  const readResponse = async (res: Response) => {
    if (!res.ok) throw new Error(`HTTP error: ${res.status}`)
    return res.json()
  }

  const handleSendMessage = (message: string) => runRequest(async signal => {
    const result = await readResponse(await fetch(`${API_URL}/chat`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message, country: selectedCountry }),
      signal,
    }))
    return result.response
  }, 'Sorry, I encountered an error. Please try again.', message)

  const handleQuickAction = (action: string) => {
    const country = encodeURIComponent(selectedCountry)
    if (action === 'Timeline') {
      runRequest(async signal => {
        const data = await readResponse(await fetch(`${API_URL}/timeline?country=${country}`, { signal }))
        const timelineText = data.steps.map((step: string, index: number) => `${index + 1}. ${step}`).join('\n')
        return `Election Timeline for ${selectedCountry}:\n${timelineText}`
      }, "Sorry, I couldn't fetch the timeline. Please try again.")
    } else if (action === 'Quiz') {
      runRequest(async signal => {
        const data = await readResponse(await fetch(`${API_URL}/quiz?country=${country}`, { signal }))
        const quizText = data.questions.map((q: { question: string; options: string[] }, index: number) =>
          `${index + 1}. ${q.question}\n${q.options.map((opt, i) => `${String.fromCharCode(65 + i)}. ${opt}`).join('\n')}`
        ).join('\n\n')
        return `Quiz for ${selectedCountry}:\n${quizText}`
      }, "Sorry, I couldn't generate the quiz. Please try again.")
    } else if (action === 'Election Process') {
      handleSendMessage(`Explain the election process in ${selectedCountry}`)
    }
  }

  return (
    <motion.div
      className="min-h-screen flex flex-col items-center justify-center p-4"
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      transition={{ duration: 0.8 }}
    >
      <motion.div
        className="w-full max-w-4xl bg-white/10 backdrop-blur-md rounded-2xl shadow-2xl p-6"
        initial={{ y: 20, opacity: 0 }}
        animate={{ y: 0, opacity: 1 }}
        transition={{ duration: 0.6, delay: 0.2 }}
      >
        <div className="flex justify-between items-center mb-6">
          <motion.h1
            className="text-3xl font-semibold text-white"
            initial={{ x: -20, opacity: 0 }}
            animate={{ x: 0, opacity: 1 }}
            transition={{ duration: 0.5, delay: 0.4 }}
          >
            Election AI Assistant
          </motion.h1>
          <CountrySelector selectedCountry={selectedCountry} onCountryChange={changeCountry} />
        </div>
        <p className="text-sm text-white/75 mb-3">Changing country starts a new conversation.</p>
        <div className="h-96 mb-6">
          <ChatBox key={selectedCountry} messages={messages} onSendMessage={handleSendMessage} isTyping={isTyping} />
        </div>
        <QuickActions onAction={handleQuickAction} disabled={isTyping} />
      </motion.div>
    </motion.div>
  )
}