"use client"
import React, { useState } from 'react'
import { useScan } from '../hooks/useScan'

export default function ScanForm(){
  const [repo, setRepo] = useState('')
  const { startScan, status, findings, score, agents, error, retry } = useScan()

  const onSubmit = async (e: React.FormEvent) =>{
    e.preventDefault()
    if(!repo) return
    startScan(repo)
  }

  return (
    <div className="bg-[var(--panel)] p-6 rounded-lg shadow-lg">
      <form onSubmit={onSubmit} className="flex gap-2">
        <input className="flex-1 p-3 rounded bg-transparent border border-gray-700" placeholder="https://github.com/user/repo" value={repo} onChange={e=>setRepo(e.target.value)} />
        <button className="px-4 py-2 bg-[var(--accent)] rounded">Scan</button>
      </form>

      <div className="mt-4">
        <div className="text-sm text-[var(--muted)]">Status: {status}</div>
        {error && <div className="mt-2 text-red-400">Error: {error}</div>}
        {score !== null && <div className="mt-4 text-2xl">Security Score: {score}/100</div>}
        {findings && findings.length>0 && (
          <div className="mt-4">
            <h3 className="font-semibold">Findings ({findings.length})</h3>
            <ul className="mt-2 space-y-2">
              {findings.map((f:any, i:number)=> (
                <li key={i} className="p-2 bg-[#071022] rounded">
                  <div className="text-sm text-[var(--muted)]">{f.source} • {f.severity}</div>
                  <div className="font-medium">{f.type} — {f.file}</div>
                  <div className="text-sm mt-1">{f.description}</div>
                </li>
              ))}
            </ul>
          </div>
        )}

        {agents && agents.length>0 && (
          <div className="mt-4">
            <h4 className="font-semibold">Agent Reasoning</h4>
            <ol className="mt-2 space-y-2">
              {agents.map((a:any,i:number)=> (
                <li key={i} className="p-2 bg-[#061426] rounded"> <strong>{a.agent}:</strong> {a.message}</li>
              ))}
            </ol>
          </div>
        )}
      </div>
    </div>
  )
}
