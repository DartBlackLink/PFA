// Five automated browser contexts, NOT human subjects, SUS responses or CSI.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {performance} from 'node:perf_hooks';
import {createHash} from 'node:crypto';
const here=path.dirname(fileURLToPath(import.meta.url));
const {chromium}=await import('@playwright/test');
const web='https://ecologistica-huancayo-web.wasmer.app';
const apiHost='ecologistica-huancayo-api.wasmer.app';
const credentialDir=process.env.ECOLOGISTICA_CREDENTIAL_DIR || path.join(process.env.LOCALAPPDATA,'EcoLogistica','credentials','wasmer-neon-20261119');
const runName=process.argv.find(x=>x.startsWith('--run='))?.slice(6)||'resultados';
if(!/^[a-zA-Z0-9_-]+$/.test(runName))throw new Error('Invalid run name');
const outputRoot=process.env.ECOLOGISTICA_QA_OUTPUT_DIR || path.resolve(here,'../../reports/semana16-publica');
const out=path.join(outputRoot,runName);fs.mkdirSync(out,{recursive:true});
const diagnostic=path.join(out,'private');fs.mkdirSync(diagnostic,{recursive:true});
const sessions=[],http=[],pageErrors=[],blockedMutations=[],tiles=[];
const report={started:new Date().toISOString(),timezone:'America/Lima',source_sha256:createHash('sha256').update(fs.readFileSync(fileURLToPath(import.meta.url))).digest('hex'),method:'Isolated Chromium contexts of the own public application; scenarios may be selected by --only',human_participants:0,automated_sessions_requested:5,sus_responses:0,sus_score:null,csi:null,operational_writes_allowed:false,sessions,http,pageErrors,blockedMutations,tiles};
function save(){fs.writeFileSync(path.join(out,'resultados.json'),JSON.stringify(report,null,2));}
const browser=await chromium.launch({headless:true});
function secret(role){return fs.readFileSync(path.join(credentialDir,'acceso-'+role+'.txt'),'utf8').match(/Contraseña: ([^\r\n]+)/)[1];}
const scenarioList=[
 {id:'A01',role:'admin',width:1440,height:1000,purpose:'Flota: consulta, filtro y rechazo de capacidad negativa sin guardar'},
 {id:'A02',role:'admin',width:390,height:844,purpose:'Pedido vacío y preferencias inválidas; solo validación sin guardar'},
 {id:'A03',role:'admin',width:768,height:1024,purpose:'Rutas: consulta de ruta QA finalizada, mapa e historial v2'},
 {id:'R01',role:'repartidor',width:1280,height:900,purpose:'Filtros activas/historial y consulta del acuse v2'},
 {id:'R02',role:'repartidor',width:360,height:800,purpose:'Tema oscuro, perfil, mapa y persistencia de sesión tras recarga'},
];
const only=process.argv.find(x=>x.startsWith('--only='))?.slice(7);
const scenarios=only?scenarioList.filter(x=>only.split(',').includes(x.id)):scenarioList;
if(!scenarios.length)throw new Error('Unknown scenario');
report.automated_sessions_requested=scenarios.length;
async function textVisible(page,words){
 // Flutter static text may live in aria-label instead of DOM innerText.
 // Keep the expected business value and require a laid-out accessible node.
 await page.waitForFunction(expected=>[...document.querySelectorAll('flt-semantics,[aria-label]')].some(el=>{
  const content=(el.getAttribute('aria-label')||'')+' '+(el.textContent||'');
  const box=el.getBoundingClientRect();const style=getComputedStyle(el);
  return content.includes(expected)&&box.width>0&&box.height>0&&style.display!=='none'&&style.visibility!=='hidden';
 }),words,{timeout:30000});
}
async function check(session,label,action){session.current_operation=label;save();const start=performance.now();await action();session.checks.push({operation:label,result:'PASS',automated_ms:Math.round(performance.now()-start)});save();}
async function field(page,name,value){
 const locator=page.getByRole('textbox',{name,exact:true});
 for(let attempt=0;attempt<2;attempt++){
  await locator.focus();await page.waitForTimeout(200);await locator.focus();
  await locator.press('ControlOrMeta+A');await locator.press('Backspace');
  await locator.pressSequentially(value,{delay:40,timeout:30000});
  if(await locator.inputValue()===value)break;
 }
 if(await locator.inputValue()!==value)throw new Error('Input did not commit');
 await locator.press('Tab');
}
async function login(page,role){
 await page.goto(web+'/#/login',{waitUntil:'domcontentloaded',timeout:60000});
 await page.locator('flutter-view').waitFor({state:'attached',timeout:60000});
 await page.waitForFunction(()=>{const p=document.querySelector('flt-semantics-placeholder');if(p)p.click();return !!document.querySelector('input[aria-label="Correo electrónico"]');},{timeout:40000});
 await field(page,'Correo electrónico',role+'@ecologistica.com');
 await field(page,'Contraseña',secret(role));
 await page.getByRole('button',{name:'Iniciar sesión',exact:true}).click();
 await page.waitForURL(new RegExp(role==='admin'?'#/dashboard':'#/repartidor'),{timeout:60000});
 await page.getByRole('heading').first().waitFor({state:'visible',timeout:30000});
}
async function menu(page,label){
 const button=page.getByRole('button',{name:label,exact:true});
 if(!await button.isVisible())await page.getByRole('button',{name:/Open navigation menu|Expandir menú/}).click();
 await page.getByRole('button',{name:label,exact:true}).click();
 const heading=label==='Flota'?'Gestión de Flota':label;
 await page.getByRole('heading',{name:heading,exact:true}).waitFor({state:'visible',timeout:30000});
}
async function screenshot(page,id){await page.screenshot({path:path.join(out,id+'.png'),fullPage:false});}
async function mapTiles(page,session){
 await check(session,'Mapa base: teselas OSM 200 y renderización',async()=>{
  if(!tiles.some(t=>t.session===session.id&&t.status===200))await page.waitForResponse(r=>new URL(r.url()).hostname.endsWith('tile.openstreetmap.org')&&r.status()===200,{timeout:30000});
  await page.waitForTimeout(3000);
 });
}
for(const scenario of scenarios){
 const session={...scenario,kind:'AUTOMATED_NOT_HUMAN',status:'RUNNING',started:new Date().toISOString(),checks:[]};sessions.push(session);save();console.log(JSON.stringify({session:scenario.id,status:'START'}));
 const context=await browser.newContext({viewport:{width:scenario.width,height:scenario.height},locale:'es-PE',timezoneId:'America/Lima'});
 const pending=new Map();
 await context.route('https://'+apiHost+'/**',async route=>{
  const req=route.request(),u=new URL(req.url());
  if(!['GET','OPTIONS'].includes(req.method())&&!(req.method()==='POST'&&u.pathname==='/api/v1/auth/login')){
   blockedMutations.push({session:scenario.id,method:req.method(),path:u.pathname});save();return route.abort('blockedbyclient');
  }
  return route.continue();
 });
 const page=await context.newPage();page.setDefaultTimeout(30000);
 page.on('request',req=>pending.set(req,performance.now()));
 page.on('response',res=>{const u=new URL(res.url());if(u.hostname.endsWith('tile.openstreetmap.org')){tiles.push({session:scenario.id,status:res.status(),host:u.hostname,path:u.pathname});save();}if(u.hostname===apiHost){const t=pending.get(res.request());http.push({session:scenario.id,method:res.request().method(),path:u.pathname,status:res.status(),roundtrip_ms:t===undefined?null:Math.round(performance.now()-t)});save();}});
 page.on('pageerror',e=>{pageErrors.push({session:scenario.id,type:e.name});save();});
 try{
  await check(session,'Login y rol esperado',()=>login(page,scenario.role));
  if(scenario.id==='A01'){
   await check(session,'Abrir Flota y filtrar solo vehículo sintético',async()=>{await menu(page,'Flota');await field(page,'Buscar por placa, tipo o año','QA-S16-001');await textVisible(page,'1 vehículo encontrado');await textVisible(page,'225 kg');});
   await check(session,'Capacidad negativa rechazada sin escritura',async()=>{await page.getByRole('button',{name:'Editar vehículo',exact:true}).click();await field(page,'Capacidad (kg)','-1');await page.getByRole('button',{name:'Guardar',exact:true}).click();await textVisible(page,'Debe ser mayor que cero');await page.getByRole('button',{name:'Cancelar',exact:true}).click();await page.getByRole('heading',{name:'Gestión de Flota'}).waitFor();});
   await screenshot(page,scenario.id);
  }else if(scenario.id==='A02'){
   await check(session,'Pedido vacío bloqueado sin crear registros',async()=>{await page.getByRole('button',{name:'Registrar pedido',exact:true}).click();await page.getByRole('button',{name:'Guardar',exact:true}).click();await textVisible(page,'Usa entre 2 y 160 caracteres');await page.getByRole('button',{name:'Cancelar',exact:true}).click();});
   await check(session,'Buscar cliente QA y consultar preferencias guardadas',async()=>{await menu(page,'Clientes');await field(page,'Buscar cliente o contacto','QA Semana16');await page.getByRole('button',{name:/^Buscar clientes/}).click();await textVisible(page,'Página 1 · 1 clientes');await textVisible(page,'16:00:00');});
   await check(session,'Franja invertida rechazada y cancelada',async()=>{await page.getByRole('button',{name:'Preferencias de entrega',exact:true}).click();await field(page,'Inicio preferido (HH:mm)','18:00');await field(page,'Fin preferido (HH:mm)','16:00');await page.getByRole('button',{name:'Guardar preferencias',exact:true}).click();await textVisible(page,'el inicio debe ser anterior al fin');await page.getByRole('button',{name:'Cancelar',exact:true}).click();});
   await screenshot(page,scenario.id);
  }else if(scenario.id==='A03'){
   await check(session,'Ruta QA finalizada consultable por ADMIN',async()=>{await menu(page,'Rutas');await page.getByRole('button',{name:/Ruta 16536b5a/}).click();await textVisible(page,'Planificación versión 2 · recibida: 2');await textVisible(page,'FINALIZADA');await textVisible(page,'-12.068046');});
   await mapTiles(page,session);await screenshot(page,scenario.id);
   await check(session,'Historial aprobado con recepción confirmada',async()=>{await page.mouse.move(scenario.width*.7,scenario.height*.7);await page.mouse.wheel(0,650);await textVisible(page,'Versión 1 → 2 · APROBADA');await textVisible(page,'Recepción confirmada:');});
  }else{
   await check(session,'Filtro activas sin pendientes tras finalizar',async()=>{await page.getByRole('checkbox',{name:'Activas',exact:true}).click();await textVisible(page,'No hay recorridos en esta vista.');});
   await check(session,'Historial conserva ruta QA',async()=>{await page.getByRole('checkbox',{name:'Historial',exact:true}).click();await page.getByRole('button',{name:/Recorrido.*QA-WEB-001.*FINALIZADA 1 entrega/}).waitFor({state:'visible'});});
   if(scenario.id==='R02')await check(session,'Tema oscuro y perfil móvil',async()=>{await page.getByRole('button',{name:/^Cambiar tema/}).click();await page.getByRole('button',{name:/Mi perfil/}).click();await textVisible(page,'Turno configurado:');});
   await check(session,'Ruta propia: v2 recibida y finalización visibles',async()=>{await page.getByRole('button',{name:/Recorrido.*QA-WEB-001.*FINALIZADA 1 entrega/}).click();await textVisible(page,'Planificación versión 2 · recibida: 2');await textVisible(page,'FINALIZADA');});
   await mapTiles(page,session);await screenshot(page,scenario.id);
   if(scenario.id==='R02')await check(session,'Sesión persiste al recargar',async()=>{await page.reload({waitUntil:'domcontentloaded'});await page.waitForURL(/#\/repartidor/);await page.getByRole('heading',{name:'Mi operación',exact:true}).waitFor();});
  }
  if(blockedMutations.some(x=>x.session===scenario.id))throw new Error('Unexpected operational write attempted');
  if(pageErrors.some(x=>x.session===scenario.id)||http.some(x=>x.session===scenario.id&&x.status>=400))throw new Error('Unexpected browser or HTTP error');
  session.status='PASS';session.finished=new Date().toISOString();delete session.current_operation;
 }catch(error){
  session.status='FAIL';session.error_type=error.name;session.failed_operation=session.current_operation;
  fs.writeFileSync(path.join(diagnostic,scenario.id+'-error.txt'),String(error.message).replace(/sqp_\w+|Bearer\s+\S+/g,'[REDACTED]'));
  try{await page.screenshot({path:path.join(diagnostic,scenario.id+'-error.png')});fs.writeFileSync(path.join(diagnostic,scenario.id+'-dom.txt'),await page.locator('body').innerText());}catch{}
 }
 save();console.log(JSON.stringify({session:scenario.id,status:session.status,checks:session.checks.length,failed_operation:session.failed_operation}));await context.close();
}
await browser.close();report.finished=new Date().toISOString();report.passed_sessions=sessions.filter(x=>x.status==='PASS').length;report.failed_sessions=sessions.filter(x=>x.status==='FAIL').length;report.passed_checks=sessions.reduce((n,s)=>n+s.checks.length,0);save();
console.log(JSON.stringify({completed:true,automated_sessions:scenarios.length,passed:report.passed_sessions,failed:report.failed_sessions,checks:report.passed_checks,human_participants:0,operational_writes:blockedMutations.length}));
if(report.failed_sessions)process.exitCode=1;
