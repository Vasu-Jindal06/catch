import './globals.css'
import React from 'react'

export const metadata = {
  title: 'SentinelAI',
  description: 'Multi-agent security intelligence platform',
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <main className="min-h-screen p-6">
          <div className="max-w-5xl mx-auto">{children}</div>
        </main>
      </body>
    </html>
  )
}
