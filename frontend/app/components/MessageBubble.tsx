'use client'

import { motion } from 'framer-motion'

interface MessageBubbleProps {
  message: string
  isUser: boolean
}

export default function MessageBubble({ message, isUser }: MessageBubbleProps) {
  return (
    <motion.div
      className={`flex ${isUser ? 'justify-end' : 'justify-start'} mb-4`}
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
    >
      <div
        className={`max-w-xs lg:max-w-md px-4 py-3 rounded-lg shadow-md ${
          isUser
            ? 'bg-blue-500 text-white'
            : 'bg-gray-700 text-white'
        }`}
      >
        {message.split('\n').map((line, index) => (
          <div key={index} className="leading-relaxed">{line}</div>
        ))}
      </div>
    </motion.div>
  )
}