"use client"
import { useState } from 'react'
import { scanRepo } from '../services/api'
import type { ScanRequest } from '../types'

export function useScan(){
  const [status, setStatus] = useState('idle')
  const [findings, setFindings] = useState<any[]>([])
  const [score, setScore] = useState<number | null>(null)
  const [agents, setAgents] = useState<any[]>([])
  const [error, setError] = useState<string | null>(null)

  async function startScan(repo_url:string){
    setStatus('cloning')
    setError(null)
    try{
      const payload: ScanRequest = { repo_url }
      setStatus('scanning')
      const res = await scanRepo(payload)
      setStatus('processing')
      setFindings(res.findings || [])
      setScore(res.security_score ?? null)
      setAgents(res.agent_reasoning || [])
      setStatus('done')
    }catch(e:any){
      setError(e?.response?.data?.detail || e.message)
      setStatus('error')
    }
  }

  return { startScan, status, findings, score, agents, error, retry: startScan }
}
