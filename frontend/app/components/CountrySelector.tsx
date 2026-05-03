'use client'

import { motion } from 'framer-motion'

interface CountrySelectorProps {
  selectedCountry: string
  onCountryChange: (country: string) => void
}

export default function CountrySelector({ selectedCountry, onCountryChange }: CountrySelectorProps) {
  return (
    <motion.select
      value={selectedCountry}
      onChange={(e) => onCountryChange(e.target.value)}
      className="bg-white/10 backdrop-blur-sm border border-white/20 rounded-lg px-4 py-2 text-white transition-all"
      whileFocus={{ scale: 1.02, borderColor: 'rgba(255,255,255,0.4)' }}
    >
      <option value="India">India</option>
      <option value="USA">USA</option>
      <option value="UK">UK</option>
    </motion.select>
  )
}