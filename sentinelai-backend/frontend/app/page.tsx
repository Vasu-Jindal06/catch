"use client"
import React from 'react'
import ScanForm from '../components/ScanForm'

export default function Page() {
  return (
    <div>
      <section className="py-12 text-center">
        <h1 className="text-4xl font-semibold mb-4">SentinelAI</h1>
        <p className="text-muted mb-6">Multi-agent security intelligence for your code</p>
        <div className="mx-auto max-w-2xl">
          <ScanForm />
        </div>
      </section>
    </div>
  )
}
