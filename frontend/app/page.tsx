"use client"
import {useState} from "react"
import {ShieldCheck, FileText, CalendarDays, Receipt, ArrowRight, ScanLine, Upload, Download, CheckCircle2} from "lucide-react"

const cases = [
  ["Aligned records","January 2026","K1","P1"],
  ["Period mismatch","December 2025","K1","P2"],
  ["Missing eligibility","January 2026","K2","P1"]
]
type Result = {delta:string|null, status:string, action:string, span:string, model:string, context:string}
export default function Home(){
  const [i,select]=useState(0)
  const [result,set]=useState<Result|null>(null)
  const [busy,wait]=useState(false)
  const [error,warn]=useState("")
  const [file,upload]=useState<File|null>(null)
  const [,period,contract,slip]=cases[i]
  function reset(){set(null);warn("")}
  async function run(){
    wait(true);reset()
    try{
      if(file && file.size>200) throw Error("Choose the supplied text template (up to 200 bytes).")
      const response=await fetch("/api/check",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({contract,slip,excerpt:await file?.text()})})
      if(!response.ok) throw Error(response.status===422?"Only the supplied synthetic contract format is supported.":"Start the FastAPI service and check the model files.")
      set(await response.json())
    }catch(e){warn(e instanceof Error?e.message:"Please try again.")}
    finally{wait(false)}
  }
  return <><header><nav><b><ShieldCheck size={28}/> PayGuard</b><small>RESEARCH PREVIEW</small></nav></header>
  <main><div className="label">SYN01 &nbsp; / &nbsp; JANUARY 2026</div>
  <h1>Overtime review</h1><p>Compare a contract, time records and a payslip. Use synthetic data only.</p>
  <section className="tabs">{cases.map(([name],n)=><button key={name} disabled={busy} aria-pressed={n===i} onClick={()=>{select(n);reset()}}><em>{'ABC'[n]}</em>{name}</button>)}</section>
  <div className="grid"><article><h2>Employment records</h2>
  <div className="row"><FileText/><div><strong>Contract · {contract}</strong><p>{contract==="K1"?"Coverage assumed for this example":"Role and coverage unknown"}</p><small>{file?.name||"contract.txt · line 1"}</small></div></div>
  <div className="row"><CalendarDays/><div><strong>Timesheet · T1–T5</strong><p>10 hours worked · January 2026</p></div></div>
  <div className="row"><Receipt/><div><strong>Payslip · {slip}</strong><p>6 hours · S$108.00</p><small>Overtime period · {period}</small></div></div>
  <div className="links"><a download href="/contract.txt"><Download size={15}/> Template</a><label><Upload size={15}/> Load .txt<input disabled={busy} type="file" accept=".txt" onChange={e=>{upload(e.target.files?.[0]||null);reset();e.target.value=""}}/></label>{file&&<button disabled={busy} onClick={()=>{upload(null);reset()}}>Reset</button>}</div>
  <button className="run" disabled={busy} onClick={run}>{busy?"Checking records…":"Check overtime"}<ArrowRight size={18}/></button></article>
  <article className="report" aria-live="polite"><div className="label">REVIEW SUMMARY</div>
  {!result?<div className="empty"><ScanLine size={46}/><h2>{busy?"Reading the contract…":error?"Check interrupted":"Ready to compare"}</h2><p>{error||"Run a check to see the extracted salary, evidence and next step."}</p></div>:
  <><h2 className="status">{result.status}</h2>
  {result.delta!=null?<><small>POTENTIAL DIFFERENCE</small><div className="amount">S${result.delta}</div>
  <div className="bar">Expected · 10 h <b>S$180.00</b></div><div className="line"/>
  <div className="bar">Reported · 6 h <b>S$108.00</b></div><div className="line short"/>
  <p>2,288 × 12 ÷ (52 × 44) × 1.5 = S$18/h</p></>:<p>Calculation withheld until the evidence is sufficient.</p>}
  <div className="note">{result.action}</div><details open><summary><CheckCircle2 size={15}/> {result.model} · extracted “{result.span}”</summary><p>{result.context}</p></details>
  <a href="https://www.mom.gov.sg/employment-practices/hours-of-work-overtime-and-rest-days" target="_blank" rel="noreferrer">MOM overtime guidance ↗</a></>}</article></div>
  <footer>Illustrative ordinary workday calculation · Human review required · No payments or claims are initiated.</footer></main></>
}
