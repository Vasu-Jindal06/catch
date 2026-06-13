export type ScanRequest = { repo_url: string }

export type Finding = {
  source: string
  type: string
  severity: string
  file?: string
  description?: string
}

export type AgentMessage = { agent: string; message: string }

export type ScanResponse = {
  repository?: string
  security_score?: number | null
  findings: Finding[]
  agent_reasoning?: AgentMessage[]
}
