import axios from 'axios'
import type { ScanRequest, ScanResponse } from '../types'

const baseURL = process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000'
const client = axios.create({ baseURL, timeout: 10 * 60 * 1000 }) // 10 minutes

export async function scanRepo(payload: ScanRequest): Promise<ScanResponse> {
  const res = await client.post('/api/v1/scan', payload)
  return res.data as ScanResponse
}
