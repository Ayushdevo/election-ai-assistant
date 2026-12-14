'use client'

import { motion } from 'framer-motion'

interface QuickActionsProps {
  onAction: (action: string) => void
  disabled: boolean
}

export default function QuickActions({ onAction, disabled }: QuickActionsProps) {
  return (
    <div className="flex space-x-4 mb-4">
      <motion.button
        type="button"
        disabled={disabled}
        onClick={() => onAction('Election Process')}
        className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-lg px-4 py-2 text-white transition-colors"
        whileHover={{ scale: 1.05, backgroundColor: 'rgba(255,255,255,0.2)' }}
        whileTap={{ scale: 0.95 }}
      >
        Election Process
      </motion.button>
      <motion.button
        type="button"
        disabled={disabled}
        onClick={() => onAction('Timeline')}
        className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-lg px-4 py-2 text-white transition-colors"
        whileHover={{ scale: 1.05, backgroundColor: 'rgba(255,255,255,0.2)' }}
        whileTap={{ scale: 0.95 }}
      >
        Timeline
      </motion.button>
      <motion.button
        type="button"
        disabled={disabled}
        onClick={() => onAction('Quiz')}
        className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-lg px-4 py-2 text-white transition-colors"
        whileHover={{ scale: 1.05, backgroundColor: 'rgba(255,255,255,0.2)' }}
        whileTap={{ scale: 0.95 }}
      >
        Quiz
      </motion.button>
    </div>
  )
}