'use client'

import { useState } from 'react'
import { motion } from 'framer-motion'
import CountrySelector from './components/CountrySelector'
import ChatBox from './components/ChatBox'
import QuickActions from './components/QuickActions'

interface Message {
  text: string
  isUser: boolean
}

export default function Home() {
  const [selectedCountry, setSelectedCountry] = useState('India')
  const [messages, setMessages] = useState<Message[]>([])
  const [isTyping, setIsTyping] = useState(false)

  const addMessage = (text: string, isUser: boolean) => {
    setMessages(prev => [...prev, { text, isUser }])
  }

  const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

  const handleSendMessage = async (message: string) => {
    addMessage(message, true)
    setIsTyping(true)
    try {
      const res = await fetch(`${API_URL}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message, country: selectedCountry }),
      })
      if (!res.ok) {
        throw new Error(`HTTP error! status: ${res.status}`)
      }
      const data = await res.json()
      addMessage(data.response, false)
    } catch (error) {
      console.error('Chat error:', error)
      addMessage('Sorry, I encountered an error. Please try again.', false)
    } finally {
      setIsTyping(false)
    }
  }

  const handleQuickAction = async (action: string) => {
    if (action === 'Timeline') {
      setIsTyping(true)
      try {
        const res = await fetch(`${API_URL}/timeline?country=${selectedCountry}`)
        if (!res.ok) {
          throw new Error(`HTTP error! status: ${res.status}`)
        }
        const data = await res.json()
        const timelineText = data.steps.map((step: string, index: number) => `${index + 1}. ${step}`).join('\n')
        addMessage(`Election Timeline for ${selectedCountry}:\n${timelineText}`, false)
      } catch (error) {
        console.error('Timeline error:', error)
        addMessage('Sorry, I couldn\'t fetch the timeline. Please try again.', false)
      } finally {
        setIsTyping(false)
      }
    } else if (action === 'Quiz') {
      setIsTyping(true)
      try {
        const res = await fetch(`${API_URL}/quiz?country=${selectedCountry}`)
        if (!res.ok) {
          throw new Error(`HTTP error! status: ${res.status}`)
        }
        const data = await res.json()
        const quizText = data.questions.map((q: any, index: number) =>
          `${index + 1}. ${q.question}\n${q.options.map((opt: string, i: number) => `${String.fromCharCode(65 + i)}. ${opt}`).join('\n')}`
        ).join('\n\n')
        addMessage(`Quiz for ${selectedCountry}:\n${quizText}`, false)
      } catch (error) {
        console.error('Quiz error:', error)
        addMessage('Sorry, I couldn\'t generate the quiz. Please try again.', false)
      } finally {
        setIsTyping(false)
      }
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
          <CountrySelector selectedCountry={selectedCountry} onCountryChange={setSelectedCountry} />
        </div>
        <div className="h-96 mb-6">
          <ChatBox messages={messages} onSendMessage={handleSendMessage} isTyping={isTyping} />
        </div>
        <QuickActions onAction={handleQuickAction} />
      </motion.div>
    </motion.div>
  )
}